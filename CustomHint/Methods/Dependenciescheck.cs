using System;
using System.IO;
using System.IO.Compression;
using System.Net.Http;
using System.Security.Cryptography;
using System.Threading.Tasks;
using Exiled.API.Features;

namespace CustomHint.Methods
{
    public class DependenciesCheck
    {
        // The latest stable release targets older game assemblies.
        private const string ArchiveUrl = "https://raw.githubusercontent.com/BTF-SCPSL/CustomHint/1.7.0-beta.1/dist/dependencies.zip";
        private const string ArchiveHash = "845be6554c71f4f5af48fe2a72a2691e9fc602f1c93ed49c4db9830eaec5a0c0";

        public static async Task CheckAndDownloadDependencies()
        {
            try
            {
                var hsm = Path.Combine(Paths.Plugins, "HintServiceMeow.dll");
                var json = Path.Combine(Paths.Plugins, "dependencies", "Newtonsoft.Json.dll");
                bool needsHsm = !File.Exists(hsm) && !File.Exists(Path.Combine(Paths.Plugins, "HintServiceMeow-Exiled.dll"));
                if (!needsHsm && File.Exists(json))
                    return;

                using var client = new HttpClient { Timeout = TimeSpan.FromSeconds(15) };
                byte[] bytes = await client.GetByteArrayAsync(ArchiveUrl).ConfigureAwait(false);
                using var sha = SHA256.Create();
                string hash = BitConverter.ToString(sha.ComputeHash(bytes)).Replace("-", "");
                if (!hash.Equals(ArchiveHash, StringComparison.OrdinalIgnoreCase))
                    throw new InvalidDataException("Unexpected dependencies.zip checksum.");

                using var archive = new ZipArchive(new MemoryStream(bytes), ZipArchiveMode.Read);
                Directory.CreateDirectory(Path.GetDirectoryName(json));
                if (needsHsm)
                    archive.GetEntry("HintServiceMeow.dll").ExtractToFile(hsm);
                if (!File.Exists(json))
                    archive.GetEntry("dependencies/Newtonsoft.Json.dll").ExtractToFile(json);

                Log.Warn("CustomHint dependencies installed. Restart the server to load them.");
            }
            catch (Exception ex)
            {
                Log.Error($"Dependency check failed: {ex.Message}. Install dependencies.zip from release 1.7.0-beta.1.");
            }
        }
    }
}
