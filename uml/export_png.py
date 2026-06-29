"""
批量导出 PlantUML (.puml) 为 PNG
通过 kroki.io 公共 API 渲染，无需 Java
"""
import sys
import io
import urllib.request
import json
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

KROKI_URL = "https://kroki.io/plantuml/png"
PUBLIC_PLANTUML = "http://www.plantuml.com/plantuml/png"


def render_via_kroki(puml_text: str) -> bytes:
    """通过 Kroki API 渲染 PlantUML"""
    data = json.dumps({
        "diagram_source": puml_text,
        "diagram_type": "plantuml"
    }).encode('utf-8')

    req = urllib.request.Request(
        KROKI_URL,
        data=data,
        headers={
            'Content-Type': 'application/json',
            'User-Agent': 'Mozilla/5.0'
        },
        method='POST'
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        if resp.status == 200:
            return resp.read()
    return None


def render_via_public(puml_text: str) -> bytes:
    """通过 plantuml.com 公开 GET 接口渲染"""
    import zlib

    compressed = zlib.compress(puml_text.encode('utf-8'), level=9)
    data = compressed[2:-4]

    charset = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"
    result = ""
    i = 0
    while i < len(data):
        if i + 2 < len(data):
            b1, b2, b3 = data[i], data[i+1], data[i+2]
            result += charset[b1 >> 2]
            result += charset[((b1 & 0x3) << 4) | (b2 >> 4)]
            result += charset[((b2 & 0xF) << 2) | (b3 >> 6)]
            result += charset[b3 & 0x3F]
            i += 3
        elif i + 1 < len(data):
            b1, b2 = data[i], data[i+1]
            result += charset[b1 >> 2]
            result += charset[((b1 & 0x3) << 4) | (b2 >> 4)]
            result += charset[((b2 & 0xF) << 2)]
            i += 2
        else:
            b1 = data[i]
            result += charset[b1 >> 2]
            result += charset[((b1 & 0x3) << 4)]
            i += 1

    url = PUBLIC_PLANTUML + "/" + result
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=30) as resp:
        if resp.status == 200:
            data = resp.read()
            if data[:4] == b'\x89PNG':
                return data
    return None


def main():
    script_dir = Path(__file__).parent
    output_dir = script_dir / "png"
    output_dir.mkdir(exist_ok=True)

    puml_files = sorted(script_dir.glob("*.puml"))
    if not puml_files:
        print("No .puml files found")
        return

    print(f"Found {len(puml_files)} PlantUML files, exporting...\n")

    success = 0
    for pf in puml_files:
        with open(pf, 'r', encoding='utf-8') as f:
            content = f.read()

        png = None
        method = ""

        # Try Kroki first (no encoding needed)
        print(f"  {pf.name} ... ", end="", flush=True)
        try:
            png = render_via_kroki(content)
            method = "kroki"
        except Exception:
            pass

        # Fallback to public plantuml
        if png is None:
            try:
                png = render_via_public(content)
                method = "plantuml.com"
            except Exception:
                pass

        if png and png[:4] == b'\x89PNG':
            out_path = output_dir / (pf.stem + '.png')
            with open(out_path, 'wb') as f:
                f.write(png)
            import struct
            w = struct.unpack('>I', png[16:20])[0]
            h = struct.unpack('>I', png[20:24])[0]
            print(f"OK ({method}) -> {out_path.name}  {w}x{h}px  hz={w > h}")
            success += 1
        else:
            print("FAILED")

    print(f"\nDone: {success}/{len(puml_files)} exported")
    print(f"Output: {output_dir}")


if __name__ == "__main__":
    main()
