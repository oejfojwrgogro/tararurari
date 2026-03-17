[app]

title = MyApp
package.name = myapp
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 0.1

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.api = 31
android.minapi = 21
android.sdk = 20
android.ndk = 23b

android.permissions = INTERNET

[buildozer]

log_level = 2
warn_on_root = 0
