# Meme Generator
Python, Flask in Pillow. Naloži sliko, vnesi besedilo in prenesi meme.

## Windows 11
Namesti Docker Desktop (WSL 2) in Git. Zaženi Docker Desktop. V PowerShellu odpri mapo projekta.

```powershell
docker build -t meme-generator .
docker run --name meme-generator -p 5000:5000 meme-generator
```
Odpri http://localhost:5000. V drugem PowerShellu izvedi `docker ps`.
Za ustavitev pritisni Ctrl+C v prvem oknu, nato `docker rm meme-generator`.
Alternativa po ustavitvi: `docker compose up --build`.

## GitHub
Na GitHubu ustvari prazen repozitorij meme-generator (brez README). Nato:
```powershell
git init
git add .
git commit -m "Meme Generator z Dockerjem"
git branch -M main
git remote add origin https://github.com/TVOJE-IME/meme-generator.git
git push -u origin main
```
Zamenjaj TVOJE-IME s svojim uporabniškim imenom. Če Git zahteva identiteto, nastavi git config user.name in git config user.email. Prijavi se, ko Git zahteva avtentikacijo.

## Dokazi
Z Win+Shift+S zajemi obrazec, rezultat, docker build, docker run, docker ps, compose up (če ga uporabiš) in GitHub homepage. Shrani v mapo dokazi poleg skripte porocilo.py po imenih, navedenih v skripti. PDF pripravi na gostitelju, ne zaganjaj Flask lokalno.
