<p align="center">
  <img src="https://github.com/BTF-SCPSL/CustomHint/blob/master/.github/logo.png?raw=true"
       alt="CustomHint Logo"
       style="max-width:100%; height:auto;" />
  <hr style="
    width: 160px;
    height: 4px;
    background-color: #e05d44;
    border: none;
    margin: 12px auto;
  " />
</p>
<div align="center">

![Downloads](https://img.shields.io/github/downloads/BTF-SCPSL/CustomHint/total?label=Downloads&style=flat-square&logo=github)
![Version](https://img.shields.io/github/v/release/BTF-SCPSL/CustomHint?label=Version&style=flat-square&logo=github)
![License](https://img.shields.io/github/license/BTF-SCPSL/CustomHint?label=License&style=flat-square&logo=github)
![Contributors](https://img.shields.io/github/contributors/BTF-SCPSL/CustomHint?label=Contributors&style=flat-square&logo=github)
![Issues](https://img.shields.io/github/issues/BTF-SCPSL/CustomHint?label=Issues&style=flat-square&logo=github)

</div>

<div align="center">
  
![Information](https://repobeats.axiom.co/api/embed/aa7588e5eac40914af302a99b6d146413eb22c41.svg "Repobeats analytics image")

</div>
<h2 align="center">
Localized READMEs
</h2>
<div align="center">
  <div>
    <img src="https://flagsapi.com/US/flat/64.png" height=30>
    <br>
    <a href="https://github.com/BTF-SCPSL/CustomHint/blob/master/READMEs/ENG.md">English</a>
  </div>
  <br>
  <div>
    <img src="https://flagsapi.com/RU/flat/64.png" height=30>
    <br>
    <a href="https://github.com/BTF-SCPSL/CustomHint/blob/master/READMEs/RUS.md">Русский</a>
  </div>
  <br>
  <div>
    <img src="https://flagsapi.com/UA/flat/64.png" height=30>
    <br>
    <a href="https://github.com/BTF-SCPSL/CustomHint/blob/master/READMEs/UA.md">Українська</a>
  </div>
  <br>
  <div>
    <img src="https://flagsapi.com/BR/flat/64.png" height=30>
    <br>
    <a href="https://github.com/BTF-SCPSL/CustomHint/blob/master/READMEs/BR.md">Português (Brasil)</a>
  </div>
  <br>
  <div>
    <img src="https://flagsapi.com/CN/flat/64.png" height=30>
    <br>
    <a href="https://github.com/BTF-SCPSL/CustomHint/blob/master/READMEs/CN.md">中文（简体）</a>
  </div>
</div>

## 1.7.0-beta.1 · SCP:SL 15 Public Beta

Use EXILED 10.0.0-beta1 with LabAPI 2 and the [BTF build of HintServiceMeow 6](https://github.com/BTF-SCPSL/HintServiceMeow/releases/tag/btf-6.0.0-beta.1-exiled10).
Stop the server, back up the previous plugins and remove duplicate HSM copies.
Extract [dependencies.zip](dist/dependencies.zip) into `EXILED/Plugins/` and place [CustomHint.dll](dist/CustomHint.dll) there.
The archive contains `HintServiceMeow.dll` and `dependencies/Newtonsoft.Json.dll`.
Restart and check the HUD toggle in Server Specific Settings.

To build from the repository root with Python 3 and .NET SDK 8, run

```sh
python3 restore_refs.py
dotnet build CustomHint.sln -c Release
```

The output is `CustomHint/Release/CustomHint.dll`. The restore script checks SHA-256 hashes of the pinned server references.
