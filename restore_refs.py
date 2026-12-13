"""Restore the exact EXILED 10 and SCP:SL 15 references used by CustomHint."""
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

BASE = "https://raw.githubusercontent.com/BTF-SCPSL/HintServiceMeow/9ed98b46a21d684ec91bc8fd9c95ef7302e0f637/"
DEST = Path(__file__).resolve().parent / "References"
FILES = {
    "Dependencies/DigitalDust.dll": "4d899ea5e78024589048b045baaf12ff8ea11d31c508367b81c13f7c4211063c",
    "Dependencies/Exiled.API.dll": "a55e989a21f059b1df399943298ab1ea648c7ac87a01815a5e30c4c60ea77d39",
    "Dependencies/Exiled.Events.dll": "566f730b29a91ead0d71ff425184eb4fea484f5e98f3e2e267b3508120830505",
    "dist/HintServiceMeow.dll": "177cb9e2c3d2b1cb3b6f2c88e77e4a4a9fd5abfab4c24a83ad9903312a437763",
    "Dependencies/LabApi.dll": "bb45433c498060dbecd3dd7c3e4bdb5e710d815e05381ccf7b13f11991db407a",
    "Dependencies/Mirror.dll": "2767d93e19feed04d9d46e84db50b57e7e9d681dd57d1f8971d039ec1357560e",
    "Dependencies/Northwood.SCPSL.dll": "6f23f7323760717752b90138fea0f90db56f6b7dea6b9f37a93a0c8dacb38198",
    "Dependencies/UnityEngine.CoreModule.dll": "2a208074a2131e4c376deca069ecdd7cd16387658bd3cdd0b04bf9021786fb10",
    "Dependencies/YamlDotNet.dll": "4096835e9924c81d9db39c9ed985e11ef8faeab3971870308e81c269d963e8f3",
}

if __name__ == "__main__":
    DEST.mkdir(exist_ok=True)
    for path, expected in FILES.items():
        target = DEST / Path(path).name
        if target.exists() and sha256(target.read_bytes()).hexdigest() == expected:
            continue
        with urlopen(BASE + path, timeout=60) as response:
            data = response.read()
        if sha256(data).hexdigest() != expected:
            raise ValueError(f"Checksum mismatch for {path}")
        target.write_bytes(data)
        print(f"Restored {target.name}")
