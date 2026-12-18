# Security

Please report vulnerabilities privately to **support@zerotick.app** (subject: "Security"). Do not open a public issue for security problems.

Include the ZeroTick version, Windows build and steps to reproduce. We will acknowledge your report and keep you updated on the fix.

Only download ZeroTick Optimizer from https://zerotick.app and verify the SHA-256 hash listed in the README.

## Update manifest signature

The built-in updater reads `https://zerotick.app/version.json` and installs only if its `signature` field is a valid RSA-2048 (PKCS#1 v1.5, SHA-256) signature, Base64 encoded, over the UTF-8 bytes of these lines, joined with `\n` and without a trailing newline:

```
ZEROTICK-UPDATE-V1
version=<version>
tag_name=<tag_name>
build=<build>
installerName=<installerName>
installerSizeBytes=<installerSizeBytes>
sha256=<sha256, uppercase>
downloadUrl=<downloadUrl>
```

The public key, also embedded in the app, in .NET XML form (`RSACryptoServiceProvider.FromXmlString`):

```
<RSAKeyValue><Modulus>4wg5AUbCSDoIWZLNYrGJPKTwBHlBBrha6Iz3AT9A9MszgC0GGqDEEyBBnmJ/G+g2PlPJB2kW3yWO+VDjiLEknKBrIOij+2XcYmfX0Mvnx/Z/gsMJamG6Cbo6O5G3FO1J/iFJCbG886rs82ECew5GmAcmH0F6ldMbC9fsrEVEJbE7YSh1VQllJ8uwDV8+zYz2OawH+aDdqDLooopUQH9dkkrsPdPEoQbCkAUSSfWzzL6CWr1pg/8NTHlJ8Idx7zk5vYP44Jft0Hu/1JRgL/CC0NWi63rdcUXDAWK5IQWnvH/KQd0+kpL2eXMpSAIuJnpBUeJDGx76D7tY//tgyzkHwQ==</Modulus><Exponent>AQAB</Exponent></RSAKeyValue>
```

SHA-256 of that line: `AE678A5F3CA9DED8DE81DF13F94E3DC633356BE558630DF47D9584FFEBC5FA43`
