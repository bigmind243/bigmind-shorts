# Outils de production BIGMIND

- `transcribe.py <modele> <dossier_sortie> <video...>` : transcription faster-whisper (FR, horodatage par mot).
- `gen_short.py <spec.json>` : fabrique un Short « Réseau en 60 s » 1080×1920 (extrait + sous-titres mot à mot + habillage + carton ABONNE-TOI).
- `specs/` : specs des Shorts (passages choisis, titres, corrections de sous-titres).
- Prérequis : ffmpeg avec libass, `pip install faster-whisper`, polices Poppins dans `/home/claude/fonts`, logo `Logo_Blank.png`.
Voir le document de projet `claude/LIRE_EN_PREMIER.md`.
