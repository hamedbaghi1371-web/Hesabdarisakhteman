from pathlib import Path
gradle = Path("android/app/build.gradle")
text = gradle.read_text()
if "signingConfigs {" not in text:
    marker = "    buildTypes {"
    signing = """    signingConfigs {
        release {
            storeFile file(System.getenv('KEYSTORE_FILE'))
            storePassword System.getenv('KEYSTORE_PASSWORD')
            keyAlias System.getenv('KEY_ALIAS')
            keyPassword System.getenv('KEY_PASSWORD')
        }
    }

"""
    if marker not in text:
        raise SystemExit("Could not locate buildTypes block in generated Android Gradle file")
    text = text.replace(marker, signing + marker, 1)
idx = text.index("    buildTypes {")
head, tail = text[:idx], text[idx:]
if "signingConfig signingConfigs.release" not in tail:
    tail = tail.replace("        release {", "        release {\n            signingConfig signingConfigs.release", 1)
gradle.write_text(head + tail)
