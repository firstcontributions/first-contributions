[![Open Source Love](https://firstcontributions.github.io/open-source-badges/badges/open-source-v1/open-source.svg)](https://github.com/firstcontributions/open-source-badges)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Open Source Helpers](https://www.codetriage.com/roshanjossey/first-contributions/badges/users.svg)](https://www.codetriage.com/roshanjossey/first-contributions)

# Sumbangan Pertama

Projek ini dibuat untuk bantu pemula buat sumbangan ("contribution") pertama mereka dengan lebih mudah. Kalau kamu nak buat sumbangan pertama, ikut je langkah-langkah di bawah.

_Kalau kamu tak selesa guna "command line", ni ada [panduan guna alat GUI](#tutorial-menggunakan-alat-lain)._

<img align="right" width="300" src="https://firstcontributions.github.io/assets/Readme/fork.png" alt="Fork repositori ini" />

#### Kalau belum ada Git dalam komputer kamu, [pasang dulu di sini](https://docs.github.com/en/get-started/quickstart/set-up-git).

## Fork repositori ini

"Fork" repositori ini dengan klik butang "Fork" di bahagian atas halaman ini.
Ini akan buat satu salinan repositori ini dalam akaun GitHub kamu.

## Klon repositori ini

<img align="right" width="300" src="https://firstcontributions.github.io/assets/Readme/clone.png" alt="Klon repositori ini" />

Sekarang, klon ("clone") repositori yang kamu dah "fork" tu ke komputer kamu. Pergi ke akaun GitHub kamu, buka repositori yang kamu dah "fork", klik butang "Code", lepas tu pilih tab "SSH" dan klik ikon "copy url to clipboard".

Buka "terminal" dan jalankan arahan Git ni:

```bash
git clone "URL yang kamu baru salin"
```

"URL yang kamu baru salin" (tanpa tanda petikan "") ialah URL untuk repositori ni ("fork" kamu bagi projek ni). Tengok langkah sebelum ni kalau nak dapatkan URL tu.

<img align="right" width="300" src="https://firstcontributions.github.io/assets/Readme/copy-to-clipboard.png" alt="Salin URL ke papan keratan" />

Contoh:

```bash
git clone git@github.com:this-is-you/first-contributions.git
```

`this-is-you` tu nama pengguna GitHub kamu. Langkah ni akan salin isi repositori `first-contributions` dari GitHub ke komputer kamu.

## Cipta branch

Masuk ke folder repositori dalam komputer kamu (kalau belum ada dalam folder tu):

```bash
cd first-contributions
```

Sekarang, buat satu "branch" baru guna arahan `git switch`:

```bash
git switch -c nama-branch-baru-kamu
```

Contoh:

```bash
git switch -c add-emma-maembong
```

<details>
<summary> <strong>Kalau dapat ralat ("error") masa guna git switch, klik sini:</strong> </summary>

Kalau keluar mesej ralat "Git: `switch` is not a git command. See `git --help`", besar kemungkinan kamu guna versi Git yang lama.

Kalau jadi macam ni, cuba guna `git checkout` pula:

```bash
git checkout -b nama-branch-baru-kamu
```

</details>

## Buat perubahan dan komit perubahan kamu

Sekarang, buka fail `Contributors.md` dalam editor teks dan tambah nama kamu. Jangan letak di paling atas atau paling bawah fail—letak je di mana-mana bahagian tengah. Lepas tu, simpan fail tu.

<img align="right" width="450" src="https://firstcontributions.github.io/assets/Readme/git-status.png" alt="git status" />

Kalau kamu buka folder projek dan jalankan `git status`, kamu akan nampak perubahan yang baru dibuat.

Masukkan perubahan tu ke dalam "branch" yang kamu baru buat guna `git add`:

```bash
git add Contributors.md
```

Sekarang, komit ("commit") perubahan tu guna `git commit`:

```bash
git commit -m "Add your-name to Contributors list"
```

Ganti `your-name` dengan nama kamu.

## Push perubahan ke GitHub

"Push" perubahan kamu guna arahan `git push`:

```bash
git push -u origin nama-branch-kamu
```

Ganti `nama-branch-kamu` dengan nama "branch" yang kamu buat tadi.

<details>
<summary> <strong>Kalau dapat ralat masa "push", klik sini:</strong> </summary>

- ### Ralat Pengesahan ("Authentication Error")
     <pre>remote: Support for password authentication was removed on August 13, 2021. Please use a personal access token instead.
  remote: Please see https://github.blog/2020-12-15-token-authentication-requirements-for-git-operations/ for more information.
  fatal: Authentication failed for 'https://github.com/&lt;your-username&gt;/first-contributions.git/'</pre>
  Ikut [panduan GitHub ni](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account) untuk buat dan tetapkan kunci SSH pada akaun kamu.

  Kamu juga boleh jalankan `git remote -v` untuk semak alamat "remote" kamu.
  
  Kalau keluar macam ni:
  <pre>origin	https://github.com/your-username/your_repo.git (fetch)
  origin	https://github.com/your-username/your_repo.git (push)</pre>
  
  tukar guna arahan ni:
  ```bash
  git remote set-url origin git@github.com:your-username/your_repo.git
  ```
  Kalau tak tukar, kamu akan terus diminta masukkan nama pengguna dan kata laluan, lepas tu dapat ralat pengesahan.
</details>

## Hantar perubahan untuk semakan

Pergi balik ke repositori kamu di GitHub, nanti akan nampak butang `Compare & pull request`. Klik butang tu.

<img style="float: right;" src="https://firstcontributions.github.io/assets/Readme/compare-and-pull.png" alt="Bandingkan dan cipta pull request" />

Sekarang, hantar "pull request" tu.

<img style="float: right;" src="https://firstcontributions.github.io/assets/Readme/submit-pull-request.png" alt="Hantar pull request" />

Tak lama lagi, saya akan gabungkan semua perubahan kamu ke dalam "branch" `main` projek ni. Kamu akan dapat e-mel pemberitahuan bila perubahan tu dah digabungkan.

## Lepas ni nak buat apa?

Tahniah! Kamu baru je habis buat aliran kerja asas _fork -> clone -> edit -> pull request_ yang kamu akan selalu guna sebagai penyumbang!

Raikan sumbangan kamu dan kongsi dengan kawan-kawan serta pengikut di [aplikasi web](https://firstcontributions.github.io/#social-share).

Kalau nak latihan lagi, cuba tengok [code contributions](https://github.com/roshanjossey/code-contributions).

Sekarang, jom mula menyumbang ke projek lain pula. Kami dah kumpulkan senarai projek yang ada isu mudah untuk kamu mula. Tengok [senarai projek dalam aplikasi web](https://firstcontributions.github.io/#project-list).

### [Bahan tambahan](../additional-material/git_workflow_scenarios/additional-material.md)

## Tutorial Menggunakan Alat Lain

| <a href="../gui-tool-tutorials/github-desktop-tutorial.md"><img alt="GitHub Desktop" src="https://desktop.github.com/images/desktop-icon.svg" width="100"></a> | <a href="../gui-tool-tutorials/github-windows-vs2017-tutorial.md"><img alt="Visual Studio 2017" src="https://upload.wikimedia.org/wikipedia/commons/c/cd/Visual_Studio_2017_Logo.svg" width="100"></a> | <a href="../gui-tool-tutorials/gitkraken-tutorial.md"><img alt="GitKraken" src="https://firstcontributions.github.io/assets/gui-tool-tutorials/gitkraken-tutorial/gk-icon.png" width="100"></a> | <a href="../gui-tool-tutorials/github-windows-vs-code-tutorial.md"><img alt="VS Code" src="https://upload.wikimedia.org/wikipedia/commons/1/1c/Visual_Studio_Code_1.35_icon.png" width=100></a> | <a href="../gui-tool-tutorials/sourcetree-macos-tutorial.md"><img alt="Sourcetree App" src="https://wac-cdn.atlassian.com/dam/jcr:81b15cde-be2e-4f4a-8af7-9436f4a1b431/Sourcetree-icon-blue.svg" width=100></a> | <a href="../gui-tool-tutorials/github-windows-intellij-tutorial.md"><img alt="IntelliJ IDEA" src="https://upload.wikimedia.org/wikipedia/commons/thumb/9/9c/IntelliJ_IDEA_Icon.svg/960px-IntelliJ_IDEA_Icon.svg.png" width=100></a> |
| --- | --- | --- | --- | --- | --- |
| [GitHub Desktop](../gui-tool-tutorials/github-desktop-tutorial.md) | [Visual Studio 2017](../gui-tool-tutorials/github-windows-vs2017-tutorial.md) | [GitKraken](../gui-tool-tutorials/gitkraken-tutorial.md) | [Visual Studio Code](../gui-tool-tutorials/github-windows-vs-code-tutorial.md) | [Atlassian Sourcetree](../gui-tool-tutorials/sourcetree-macos-tutorial.md) | [IntelliJ IDEA](../gui-tool-tutorials/github-windows-intellij-tutorial.md) |
