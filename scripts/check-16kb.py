# Lists the native libraries in the release APK and warns if any is not aligned for 16 KB memory pages
# (Google Play requires 16 KB support for apps that target Android 15+ and ship native code).
import glob, struct, sys, zipfile

bad = 0
for apk in glob.glob('android/app/build/outputs/apk/release/*.apk'):
    z = zipfile.ZipFile(apk)
    for info in z.infolist():
        if not info.filename.endswith('.so') or not ('arm64-v8a' in info.filename or 'x86_64' in info.filename):
            continue
        d = z.read(info.filename)
        phoff = struct.unpack_from('<Q', d, 32)[0]
        phentsize, phnum = struct.unpack_from('<HH', d, 54)
        aligns = [struct.unpack_from('<Q', d, phoff + i * phentsize + 48)[0]
                  for i in range(phnum) if struct.unpack_from('<I', d, phoff + i * phentsize)[0] == 1]
        ok = min(aligns) >= 16384
        print(f"{'OK ' if ok else 'BAD'} {info.filename} (LOAD align {min(aligns)})")
        if not ok:
            bad += 1
            print(f"::warning::{info.filename} is not 16 KB aligned")
print('16 KB check:', 'all native libraries OK' if not bad else f'{bad} not aligned')
