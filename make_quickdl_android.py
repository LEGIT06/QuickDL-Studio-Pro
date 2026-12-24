import os
import zipfile

ROOT = "QuickDL-Android"

FILES = {
    ".gitignore": r"""
.gradle/
build/
app/build/
.idea/
*.iml
local.properties
""".lstrip(),

    "gradle.properties": r"""
org.gradle.jvmargs=-Xmx3072m -Dfile.encoding=UTF-8
android.useAndroidX=true
android.nonTransitiveRClass=true
""".lstrip(),

    "settings.gradle": r"""
pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}

dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
        maven { url 'https://jitpack.io' }
    }
}

rootProject.name = "QuickDL-Android"
include ':app'
""".lstrip(),

    "build.gradle": r"""
plugins {
    id 'com.android.application' version '8.5.2' apply false
    id 'org.jetbrains.kotlin.android' version '1.9.24' apply false
}
""".lstrip(),

    "app/proguard-rules.pro": r"""
# Keep youtubedl-android classes intact
-keep class com.yausername.** { *; }
""".lstrip(),

    "app/build.gradle": r"""
plugins {
    id 'com.android.application'
    id 'org.jetbrains.kotlin.android'
}

android {
    namespace 'com.legit06.quickdl'
    compileSdk 34

    defaultConfig {
        applicationId "com.legit06.quickdl"
        minSdk 24
        targetSdk 34
        versionCode 1
        versionName "1.0.0"

        ndk {
            abiFilters 'arm64-v8a', 'armeabi-v7a'
        }
    }

    buildTypes {
        release {
            minifyEnabled false
            proguardFiles getDefaultProguardFile('proguard-android-optimize.txt'), 'proguard-rules.pro'
        }
    }

    compileOptions {
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }

    kotlinOptions {
        jvmTarget = '17'
    }

    packaging {
        jniLibs {
            useLegacyPackaging = true
        }
    }
}

dependencies {
    implementation 'androidx.core:core-ktx:1.13.1'
    implementation 'androidx.appcompat:appcompat:1.7.0'
    implementation 'com.google.android.material:material:1.12.0'
    implementation 'androidx.constraintlayout:constraintlayout:2.1.4'
    implementation 'androidx.lifecycle:lifecycle-runtime-ktx:2.8.4'
    implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-android:1.8.1'

    implementation 'io.github.junkfood02.youtubedl-android:library:0.17.2'
    implementation 'io.github.junkfood02.youtubedl-android:ffmpeg:0.17.2'
}
""".lstrip(),

    "app/src/main/AndroidManifest.xml": r"""
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission
        android:name="android.permission.WRITE_EXTERNAL_STORAGE"
        android:maxSdkVersion="28" />
    <uses-permission
        android:name="android.permission.READ_EXTERNAL_STORAGE"
        android:maxSdkVersion="32" />

    <application
        android:allowBackup="true"
        android:extractNativeLibs="true"
        android:icon="@drawable/ic_launcher"
        android:label="QuickDL Studio"
        android:requestLegacyExternalStorage="true"
        android:supportsRtl="true"
        android:theme="@style/Theme.QuickDL"
        android:usesCleartextTraffic="true">

        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:windowSoftInputMode="adjustResize">

            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>

            <intent-filter>
                <action android:name="android.intent.action.SEND" />
                <category android:name="android.intent.category.DEFAULT" />
                <data android:mimeType="text/plain" />
            </intent-filter>
        </activity>

    </application>
</manifest>
""".lstrip(),

    "app/src/main/res/drawable/ic_launcher.xml": r"""
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:fillColor="#08070d"
        android:pathData="M0,0h108v108h-108z" />
    <path
        android:fillColor="#7c3aed"
        android:pathData="M54,18a36,36 0 1,0 0,72a36,36 0 1,0 0,-72zM54,28a26,26 0 1,1 0,52a26,26 0 1,1 0,-52z" />
    <path
        android:fillColor="#06b6d4"
        android:pathData="M49,36h10v22h11l-16,17l-16,-17h11z" />
</vector>
""".lstrip(),

    "app/src/main/res/values/themes.xml": r"""
<resources>
    <style name="Theme.QuickDL" parent="Theme.Material3.Dark.NoActionBar">
        <item name="colorPrimary">#7c3aed</item>
        <item name="colorOnPrimary">#ffffff</item>
        <item name="colorSecondary">#06b6d4</item>
        <item name="android:statusBarColor">#08070d</item>
        <item name="android:navigationBarColor">#08070d</item>
        <item name="android:windowBackground">#08070d</item>
    </style>
</resources>
""".lstrip(),

    "app/src/main/res/layout/activity_main.xml": r"""
<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#08070d"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="20dp">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="QuickDL Studio Pro"
            android:textColor="#ffffff"
            android:textSize="26sp"
            android:textStyle="bold" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="4dp"
            android:layout_marginBottom="20dp"
            android:text="Local yt-dlp + FFmpeg • Direct Mobile IP"
            android:textColor="#9ca3af"
            android:textSize="13sp" />

        <com.google.android.material.textfield.TextInputLayout
            style="@style/Widget.Material3.TextInputLayout.OutlinedBox"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:hint="Paste YouTube / Instagram / X link"
            app:boxStrokeColor="#7c3aed"
            app:hintTextColor="#a78bfa">

            <com.google.android.material.textfield.TextInputEditText
                android:id="@+id/urlInput"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:inputType="textUri"
                android:maxLines="3"
                android:textColor="#ffffff" />
        </com.google.android.material.textfield.TextInputLayout>

        <com.google.android.material.button.MaterialButton
            android:id="@+id/btnPaste"
            style="@style/Widget.Material3.Button.TonalButton"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="10dp"
            android:text="Paste Clipboard" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="18dp"
            android:layout_marginBottom="8dp"
            android:text="Format &amp; Quality"
            android:textColor="#d1d5db"
            android:textSize="14sp"
            android:textStyle="bold" />

        <com.google.android.material.chip.ChipGroup
            android:id="@+id/chipGroupQuality"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            app:selectionRequired="true"
            app:singleSelection="true">

            <com.google.android.material.chip.Chip
                android:id="@+id/chipBest"
                style="@style/Widget.Material3.Chip.Filter"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:checked="true"
                android:text="Best MP4" />

            <com.google.android.material.chip.Chip
                android:id="@+id/chip1080"
                style="@style/Widget.Material3.Chip.Filter"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="1080p" />

            <com.google.android.material.chip.Chip
                android:id="@+id/chip720"
                style="@style/Widget.Material3.Chip.Filter"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="720p" />

            <com.google.android.material.chip.Chip
                android:id="@+id/chip480"
                style="@style/Widget.Material3.Chip.Filter"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="480p" />

            <com.google.android.material.chip.Chip
                android:id="@+id/chipAudio"
                style="@style/Widget.Material3.Chip.Filter"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Audio MP3" />
        </com.google.android.material.chip.ChipGroup>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="20dp"
            android:orientation="horizontal">

            <com.google.android.material.button.MaterialButton
                android:id="@+id/btnDownload"
                android:layout_width="0dp"
                android:layout_height="54dp"
                android:layout_marginEnd="8dp"
                android:layout_weight="1"
                android:backgroundTint="#7c3aed"
                android:enabled="false"
                android:text="Download"
                android:textColor="#ffffff" />

            <com.google.android.material.button.MaterialButton
                android:id="@+id/btnUpdate"
                style="@style/Widget.Material3.Button.OutlinedButton"
                android:layout_width="wrap_content"
                android:layout_height="54dp"
                android:enabled="false"
                android:text="Update yt-dlp"
                android:textColor="#c4b5fd"
                app:strokeColor="#7c3aed" />
        </LinearLayout>

        <com.google.android.material.progressindicator.LinearProgressIndicator
            android:id="@+id/progressBar"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="20dp"
            android:indeterminate="true"
            android:max="100"
            app:indicatorColor="#06b6d4"
            app:trackColor="#1f1d2e" />

        <TextView
            android:id="@+id/statusText"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="10dp"
            android:text="Initializing local yt-dlp &amp; FFmpeg engine..."
            android:textColor="#e5e7eb"
            android:textSize="14sp" />

        <TextView
            android:id="@+id/logText"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="14dp"
            android:background="#12101d"
            android:fontFamily="monospace"
            android:minHeight="140dp"
            android:padding="12dp"
            android:text="Ready logs will appear here."
            android:textColor="#9ca3af"
            android:textSize="12sp" />

    </LinearLayout>
</ScrollView>
""".lstrip(),

    "app/src/main/java/com/legit06/quickdl/MainActivity.kt": r"""
package com.legit06.quickdl

import android.Manifest
import android.content.ClipboardManager
import android.content.ContentValues
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import android.os.Bundle
import android.os.Environment
import android.provider.MediaStore
import android.webkit.MimeTypeMap
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import androidx.lifecycle.lifecycleScope
import com.google.android.material.button.MaterialButton
import com.google.android.material.chip.ChipGroup
import com.google.android.material.progressindicator.LinearProgressIndicator
import com.google.android.material.textfield.TextInputEditText
import com.yausername.ffmpeg.FFmpeg
import com.yausername.youtubedl_android.YoutubeDL
import com.yausername.youtubedl_android.YoutubeDLRequest
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.io.File
import java.io.FileInputStream
import java.io.FileOutputStream

class MainActivity : AppCompatActivity() {

    private lateinit var urlInput: TextInputEditText
    private lateinit var btnPaste: MaterialButton
    private lateinit var chipGroupQuality: ChipGroup
    private lateinit var btnDownload: MaterialButton
    private lateinit var btnUpdate: MaterialButton
    private lateinit var progressBar: LinearProgressIndicator
    private lateinit var statusText: TextView
    private lateinit var logText: TextView

    private var engineReady = false
    private var busy = false

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        urlInput = findViewById(R.id.urlInput)
        btnPaste = findViewById(R.id.btnPaste)
        chipGroupQuality = findViewById(R.id.chipGroupQuality)
        btnDownload = findViewById(R.id.btnDownload)
        btnUpdate = findViewById(R.id.btnUpdate)
        progressBar = findViewById(R.id.progressBar)
        statusText = findViewById(R.id.statusText)
        logText = findViewById(R.id.logText)

        handleIncomingShare(intent)

        btnPaste.setOnClickListener {
            val clipboard = getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager
            val clipText = clipboard.primaryClip?.getItemAt(0)?.coerceToText(this)?.toString()
            if (!clipText.isNullOrBlank()) {
                urlInput.setText(extractUrl(clipText))
            } else {
                Toast.makeText(this, "Clipboard is empty", Toast.LENGTH_SHORT).show()
            }
        }

        btnDownload.setOnClickListener { startDownload() }
        btnUpdate.setOnClickListener { updateYtDlp() }

        initEngine()
    }

    private fun handleIncomingShare(incoming: Intent?) {
        if (incoming?.action == Intent.ACTION_SEND && incoming.type == "text/plain") {
            val shared = incoming.getStringExtra(Intent.EXTRA_TEXT)
            if (!shared.isNullOrBlank()) {
                urlInput.setText(extractUrl(shared))
            }
        }
    }

    private fun extractUrl(raw: String): String {
        val match = Regex("https?://\\S+").find(raw)
        return match?.value ?: raw.trim()
    }

    private fun initEngine() {
        lifecycleScope.launch(Dispatchers.IO) {
            try {
                YoutubeDL.getInstance().init(applicationContext)
                FFmpeg.getInstance().init(applicationContext)
                engineReady = true
                withContext(Dispatchers.Main) {
                    progressBar.isIndeterminate = false
                    progressBar.progress = 0
                    btnDownload.isEnabled = true
                    btnUpdate.isEnabled = true
                    statusText.text = "Engine ready. Tap 'Update yt-dlp' once for latest fixes."
                    logText.text = "yt-dlp + FFmpeg initialized locally."
                }
            } catch (e: Exception) {
                withContext(Dispatchers.Main) {
                    progressBar.isIndeterminate = false
                    statusText.text = "Engine init failed: ${e.message}"
                    logText.text = e.stackTraceToString()
                }
            }
        }
    }

    private fun updateYtDlp() {
        if (!engineReady || busy) return
        setBusy(true, "Updating yt-dlp binary...")
        lifecycleScope.launch(Dispatchers.IO) {
            try {
                val status = YoutubeDL.getInstance().updateYoutubeDL(applicationContext)
                withContext(Dispatchers.Main) {
                    setBusy(false, "yt-dlp update status: ${status?.name ?: "DONE"}")
                    logText.text = "Update completed: ${status?.name ?: "OK"}"
                }
            } catch (e: Exception) {
                withContext(Dispatchers.Main) {
                    setBusy(false, "Update failed: ${e.message}")
                    logText.text = e.message ?: "Unknown update error"
                }
            }
        }
    }

    private fun startDownload() {
        if (!engineReady || busy) return
        val url = extractUrl(urlInput.text?.toString().orEmpty())
        if (url.isBlank()) {
            Toast.makeText(this, "Paste a valid link first", Toast.LENGTH_SHORT).show()
            return
        }

        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.Q) {
            val granted = ContextCompat.checkSelfPermission(
                this,
                Manifest.permission.WRITE_EXTERNAL_STORAGE
            ) == PackageManager.PERMISSION_GRANTED
            if (!granted) {
                ActivityCompat.requestPermissions(
                    this,
                    arrayOf(Manifest.permission.WRITE_EXTERNAL_STORAGE),
                    101
                )
                return
            }
        }

        val selectedChipId = chipGroupQuality.checkedChipId
        setBusy(true, "Fetching video info & starting download...")
        logText.text = "Target: $url\nRunning locally on device IP..."

        lifecycleScope.launch(Dispatchers.IO) {
            val tempDir = File(cacheDir, "dl_${System.currentTimeMillis()}").apply { mkdirs() }
            try {
                val request = YoutubeDLRequest(url)
                request.addOption("--no-mtime")
                request.addOption("--restrict-filenames")
                request.addOption("-o", "${tempDir.absolutePath}/%(title).80s.%(ext)s")

                when (selectedChipId) {
                    R.id.chip1080 -> {
                        request.addOption("-f", "bv*[height<=1080]+ba/b[height<=1080]/best")
                        request.addOption("--merge-output-format", "mp4")
                    }
                    R.id.chip720 -> {
                        request.addOption("-f", "bv*[height<=720]+ba/b[height<=720]/best")
                        request.addOption("--merge-output-format", "mp4")
                    }
                    R.id.chip480 -> {
                        request.addOption("-f", "bv*[height<=480]+ba/b[height<=480]/best")
                        request.addOption("--merge-output-format", "mp4")
                    }
                    R.id.chipAudio -> {
                        request.addOption("-x")
                        request.addOption("--audio-format", "mp3")
                        request.addOption("--audio-quality", "0")
                    }
                    else -> {
                        request.addOption("-f", "bv*+ba/b")
                        request.addOption("--merge-output-format", "mp4")
                    }
                }

                YoutubeDL.getInstance().execute(request, "quickdl_task") { progress, eta, line ->
                    lifecycleScope.launch(Dispatchers.Main) {
                        if (progress >= 0f) {
                            progressBar.isIndeterminate = false
                            progressBar.progress = progress.toInt().coerceIn(0, 100)
                            statusText.text = "Downloading: ${progress.toInt()}% (ETA: ${eta}s)"
                        }
                        if (line.isNotBlank()) {
                            logText.text = line
                        }
                    }
                }

                val outputFiles = tempDir.listFiles()?.filter {
                    it.isFile && !it.name.endsWith(".part") && !it.name.endsWith(".ytdl") && !it.name.endsWith(".tmp")
                }.orEmpty()

                if (outputFiles.isEmpty()) {
                    throw IllegalStateException("No output media file was produced.")
                }

                val savedNames = mutableListOf<String>()
                for (file in outputFiles) {
                    saveToDownloads(file)
                    savedNames.add(file.name)
                }

                withContext(Dispatchers.Main) {
                    progressBar.isIndeterminate = false
                    progressBar.progress = 100
                    setBusy(false, "Saved to Downloads/QuickDL")
                    logText.text = "Completed:\n" + savedNames.joinToString("\n")
                    Toast.makeText(this@MainActivity, "Saved to Downloads/QuickDL", Toast.LENGTH_LONG).show()
                }
            } catch (e: Exception) {
                withContext(Dispatchers.Main) {
                    progressBar.isIndeterminate = false
                    progressBar.progress = 0
                    setBusy(false, "Download failed")
                    logText.text = "Error: ${e.message}\n\nTip: Tap 'Update yt-dlp' and retry."
                }
            } finally {
                tempDir.deleteRecursively()
            }
        }
    }

    private fun saveToDownloads(sourceFile: File) {
        val ext = sourceFile.extension.lowercase()
        val mime = MimeTypeMap.getSingleton().getMimeTypeFromExtension(ext) ?: "application/octet-stream"

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            val values = ContentValues().apply {
                put(MediaStore.Downloads.DISPLAY_NAME, sourceFile.name)
                put(MediaStore.Downloads.MIME_TYPE, mime)
                put(MediaStore.Downloads.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS + "/QuickDL")
                put(MediaStore.Downloads.IS_PENDING, 1)
            }
            val resolver = contentResolver
            val uri = resolver.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, values)
                ?: throw IllegalStateException("Could not create file in Downloads/QuickDL")

            resolver.openOutputStream(uri)?.use { out ->
                FileInputStream(sourceFile).use { input -> input.copyTo(out) }
            }
            values.clear()
            values.put(MediaStore.Downloads.IS_PENDING, 0)
            resolver.update(uri, values, null, null)
        } else {
            @Suppress("DEPRECATION")
            val dir = File(
                Environment.getExternalStoragePublicDirectory(Environment.DIRECTORY_DOWNLOADS),
                "QuickDL"
            ).apply { mkdirs() }
            val dest = File(dir, sourceFile.name)
            FileInputStream(sourceFile).use { input ->
                FileOutputStream(dest).use { out -> input.copyTo(out) }
            }
        }
    }

    private fun setBusy(isBusy: Boolean, message: String) {
        busy = isBusy
        btnDownload.isEnabled = !isBusy && engineReady
        btnUpdate.isEnabled = !isBusy && engineReady
        progressBar.isIndeterminate = isBusy
        statusText.text = message
    }
}
""".lstrip(),

    ".github/workflows/build.yml": r"""
name: Build QuickDL Android APK

on:
  push:
    branches: [ main ]
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-latest

    steps:
     - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up JDK 17
        uses: actions/setup-java@v4
        with:
          distribution: 'temurin'
          java-version: '17'

      - name: Set up Gradle
        uses: gradle/actions/setup-gradle@v4
        with:
          gradle-version: '8.7'

      - name: Compile Debug APK
        run: gradle assembleDebug --no-daemon --stacktrace

      - name: Upload QuickDL APK Artifact
        uses: actions/upload-artifact@v4
        with:
          name: QuickDL-Android-APK
          path: app/build/outputs/apk/debug/app-debug.apk
""".lstrip(),
}

for rel_path, content in FILES.items():
    full_path = os.path.join(ROOT, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

zip_name = f"{ROOT}.zip"
with zipfile.ZipFile(zip_name, "w", zipfile.ZIP_DEFLATED) as zf:
    for folder, _, filenames in os.walk(ROOT):
        for filename in filenames:
            filepath = os.path.join(folder, filename)
            zf.write(filepath, os.path.relpath(filepath, ROOT))

print(f"Created folder '{ROOT}/' and archive '{zip_name}' successfully.")
