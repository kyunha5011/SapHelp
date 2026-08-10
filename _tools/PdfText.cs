using System;
using System.Collections.Generic;
using System.IO;
using System.IO.Compression;
using System.Text;
using System.Text.RegularExpressions;

public class PdfText
{
    static Encoding L1 = Encoding.GetEncoding(28591);

    static byte[] Inflate(byte[] data)
    {
        try
        {
            using (var ms = new MemoryStream(data))
            {
                ms.ReadByte(); ms.ReadByte(); // zlib header
                using (var ds = new DeflateStream(ms, CompressionMode.Decompress))
                using (var o = new MemoryStream())
                {
                    ds.CopyTo(o);
                    return o.ToArray();
                }
            }
        }
        catch { return null; }
    }

    class Obj { public string Dict; public int SStart = -1; public int SEnd = -1; }

    Dictionary<int, Obj> objs = new Dictionary<int, Obj>();
    List<int> order = new List<int>();
    byte[] bytes;
    string txt;

    void Index()
    {
        foreach (Match m in Regex.Matches(txt, @"(?<![0-9])(\d+)\s+0\s+obj"))
        {
            int num = int.Parse(m.Groups[1].Value);
            int start = m.Index + m.Length;
            int endObj = txt.IndexOf("endobj", start, StringComparison.Ordinal);
            if (endObj < 0) endObj = txt.Length;
            int sp = txt.IndexOf("stream", start, StringComparison.Ordinal);
            var o = new Obj();
            if (sp >= 0 && sp < endObj)
            {
                o.Dict = txt.Substring(start, sp - start);
                int ds = sp + 6;
                if (ds < txt.Length && txt[ds] == '\r') ds++;
                if (ds < txt.Length && txt[ds] == '\n') ds++;
                int de = txt.IndexOf("endstream", ds, StringComparison.Ordinal);
                o.SStart = ds; o.SEnd = de;
            }
            else o.Dict = txt.Substring(start, endObj - start);
            objs[num] = o;
            order.Add(num);
        }
    }

    string StreamText(int num)
    {
        Obj o;
        if (!objs.TryGetValue(num, out o) || o.SStart < 0 || o.SEnd <= o.SStart) return null;
        int len = o.SEnd - o.SStart;
        var chunk = new byte[len];
        Array.Copy(bytes, o.SStart, chunk, 0, len);
        if (o.Dict.Contains("FlateDecode"))
        {
            var inf = Inflate(chunk);
            if (inf == null) return null;
            return L1.GetString(inf);
        }
        return L1.GetString(chunk);
    }

    static Dictionary<int, string> ParseCMap(string c)
    {
        var map = new Dictionary<int, string>();
        foreach (Match m in Regex.Matches(c, @"beginbfchar(.*?)endbfchar", RegexOptions.Singleline))
            foreach (Match p in Regex.Matches(m.Groups[1].Value, @"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>"))
            {
                int src = Convert.ToInt32(p.Groups[1].Value, 16);
                string dh = p.Groups[2].Value; var sb = new StringBuilder();
                for (int i = 0; i + 4 <= dh.Length; i += 4) sb.Append((char)Convert.ToInt32(dh.Substring(i, 4), 16));
                map[src] = sb.ToString();
            }
        foreach (Match m in Regex.Matches(c, @"beginbfrange(.*?)endbfrange", RegexOptions.Singleline))
            foreach (Match p in Regex.Matches(m.Groups[1].Value, @"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>"))
            {
                int lo = Convert.ToInt32(p.Groups[1].Value, 16);
                int hi = Convert.ToInt32(p.Groups[2].Value, 16);
                string bh = p.Groups[3].Value;
                int bas = Convert.ToInt32(bh.Substring(0, Math.Min(4, bh.Length)), 16);
                if (hi - lo > 5000) continue;
                for (int k = lo; k <= hi; k++) map[k] = ((char)(bas + (k - lo))).ToString();
            }
        return map;
    }

    Dictionary<int, Dictionary<int, string>> fontCmap = new Dictionary<int, Dictionary<int, string>>();

    void BuildFonts()
    {
        foreach (var kv in objs)
        {
            var m = Regex.Match(kv.Value.Dict, @"/ToUnicode\s+(\d+)\s+0\s+R");
            if (!m.Success) continue;
            var c = StreamText(int.Parse(m.Groups[1].Value));
            if (c != null) fontCmap[kv.Key] = ParseCMap(c);
        }
    }

    static string Balanced(string s, int from)
    {
        int i = s.IndexOf("<<", from, StringComparison.Ordinal);
        if (i < 0) return null;
        int depth = 0, j = i;
        while (j < s.Length - 1)
        {
            if (s[j] == '<' && s[j + 1] == '<') { depth++; j += 2; continue; }
            if (s[j] == '>' && s[j + 1] == '>') { depth--; j += 2; if (depth == 0) return s.Substring(i, j - i); continue; }
            j++;
        }
        return null;
    }

    static Regex RxOps = new Regex(@"/([A-Za-z0-9#\.\+\-]+)\s+[\d\.]+\s+Tf|<([0-9A-Fa-f\s]+)>\s*Tj|\[([^\]]*)\]\s*TJ|(ET)", RegexOptions.Compiled);
    static Regex RxHex = new Regex(@"<([0-9A-Fa-f\s]+)>", RegexOptions.Compiled);

    public static string Extract(string path)
    {
        var p = new PdfText();
        p.bytes = File.ReadAllBytes(path);
        p.txt = L1.GetString(p.bytes);
        p.Index();
        p.BuildFonts();

        var sb = new StringBuilder();
        int pageNo = 0;
        foreach (int num in p.order)
        {
            var d = p.objs[num].Dict;
            if (!Regex.IsMatch(d, @"/Type\s*/Page[^s]")) continue;
            pageNo++;

            var fmap = new Dictionary<string, int>();
            string res = null;
            var rm = Regex.Match(d, @"/Resources\s+(\d+)\s+0\s+R");
            if (rm.Success) { Obj ro; if (p.objs.TryGetValue(int.Parse(rm.Groups[1].Value), out ro)) res = ro.Dict; }
            else if (d.Contains("/Resources")) res = Balanced(d, d.IndexOf("/Resources", StringComparison.Ordinal));
            if (res != null)
            {
                string fs = null;
                var fm = Regex.Match(res, @"/Font\s+(\d+)\s+0\s+R");
                if (fm.Success) { Obj fo; if (p.objs.TryGetValue(int.Parse(fm.Groups[1].Value), out fo)) fs = fo.Dict; }
                else if (res.Contains("/Font")) fs = Balanced(res, res.IndexOf("/Font", StringComparison.Ordinal));
                if (fs != null)
                    foreach (Match e in Regex.Matches(fs, @"/([A-Za-z0-9#\.\+\-]+)\s+(\d+)\s+0\s+R"))
                        fmap[e.Groups[1].Value] = int.Parse(e.Groups[2].Value);
            }

            var cnums = new List<int>();
            var cm = Regex.Match(d, @"/Contents\s+(\d+)\s+0\s+R");
            if (cm.Success) cnums.Add(int.Parse(cm.Groups[1].Value));
            else
            {
                var am = Regex.Match(d, @"/Contents\s*\[([^\]]*)\]");
                if (am.Success)
                    foreach (Match e in Regex.Matches(am.Groups[1].Value, @"(\d+)\s+0\s+R"))
                        cnums.Add(int.Parse(e.Groups[1].Value));
            }
            var content = new StringBuilder();
            foreach (int cn in cnums) { var t = p.StreamText(cn); if (t != null) content.Append(t).Append('\n'); }
            if (content.Length == 0) continue;

            sb.Append('\n').Append("<<<PAGE ").Append(pageNo).Append(">>>\n");

            Dictionary<int, string> cur = null;
            var line = new StringBuilder();
            foreach (Match m in RxOps.Matches(content.ToString()))
            {
                if (m.Groups[1].Success)
                {
                    cur = null;
                    int fo;
                    if (fmap.TryGetValue(m.Groups[1].Value, out fo))
                    {
                        Dictionary<int, string> cmv;
                        if (p.fontCmap.TryGetValue(fo, out cmv)) cur = cmv;
                    }
                    continue;
                }
                if (m.Groups[4].Success)
                {
                    if (line.Length > 0) { sb.Append(line.ToString().TrimEnd()).Append('\n'); line.Clear(); }
                    continue;
                }
                var hexes = new List<string>();
                if (m.Groups[2].Success) hexes.Add(m.Groups[2].Value);
                else foreach (Match h in RxHex.Matches(m.Groups[3].Value)) hexes.Add(h.Groups[1].Value);
                foreach (var hx in hexes)
                {
                    var hex = Regex.Replace(hx, @"\s", "");
                    for (int i = 0; i + 4 <= hex.Length; i += 4)
                    {
                        int code = Convert.ToInt32(hex.Substring(i, 4), 16);
                        string g;
                        if (cur != null && cur.TryGetValue(code, out g)) line.Append(g);
                        else line.Append('?');
                    }
                }
            }
            if (line.Length > 0) sb.Append(line.ToString().TrimEnd()).Append('\n');
        }
        return sb.ToString();
    }
}
