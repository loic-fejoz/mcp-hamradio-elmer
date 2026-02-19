# Elmer-RF MCP Server

Un serveur Model Context Protocol (MCP) conçu pour assister l'apprentissage de l'électronique radioamateur via la méthode socratique
(comme dans l'expérience PS2 PAL).

Ce serveur fournit des outils de calcul RF précis et des invites pédagogiques pour aider les mentors (Elmers) et les étudiants.

## Fonctionnalités

### Outils (Tools)
- **`calculate_impedance`** : Calcule la réactance inductive ($X_L$) ou capacitive ($X_C$).
- **`calculate_resonance`** : Calcule la fréquence de résonance pour un circuit LC.
- **`design_low_pass_pi`** : Calcule les composants d'un filtre passe-bas en Pi (Butterworth).
- **`toroid_calculator`** : Estime l'inductance pour des tores courants (T37-6, T50-2, FT37-43).
- **`db_power_converter`** : Convertit la puissance entre Watts et dBm.
- **`ohm_law`** : Résout la loi d'Ohm/Puissance pour la variable manquante ($P=UI, U=RI$).
- **`amplifier_bias_calculator`** : Calcule les points de polarisation pour un amplificateur à transistor.
- **`impedance_matching_network`** : Calcule les réseaux d'adaptation d'impédance (L, Pi, T).

### Ressources (Resources)
- **`syllabus`** (`syllabus://hamradio`) : Fournit le syllabus complet de l'examen radioamateur (HAREC).
- **`essential-formulas`** (`essential-formulas://rf-basics`) : Fournit les formules RF essentielles.

### Invites (Prompts)
- **`socratic_prompt`** : Fournit une invite système pour guider l'IA à adopter un rôle de mentor socratique.

## Prérequis

- [uv](https://github.com/astral-sh/uv) doit être installé sur votre système.

## Installation et Lancement

Ce projet utilise `uv` pour la gestion des dépendances et l'exécution. Aucune installation manuelle d'environnement virtuel n'est nécessaire.

Pour lancer le serveur en mode développement/test local :

```bash
uv run server.py
```

## Configuration pour Claude Desktop

Pour utiliser ce serveur avec Claude Desktop, ajoutez la configuration suivante à votre fichier `claude_desktop_config.json` :

### Sur MacOS
`~/Library/Application Support/Claude/claude_desktop_config.json`

### Sur Windows
`%APPDATA%\Claude\claude_desktop_config.json`

### Configuration JSON

```json
{
  "mcpServers": {
    "elmer-rf": {
      "command": "uv",
      "args": [
        "run",
        "--with",
        "mcp[cli]",
        "--with",
        "fastmcp",
        "--with",
        "numpy",
        "--with",
        "scipy",
        "server.py"
      ],
      "cwd": "/chemin/absolu/vers/mcp-hamradio-elmer"
    }
  }
}
```

> **Note :** Remplacez `/chemin/absolu/vers/mcp-hamradio-elmer` par le chemin réel où vous avez cloné ou créé ce projet.

## Configuration pour Goose

Ajoutez la configuration suivante dans `~/.config/goose/config.yaml` :

```yaml
extensions:
  elmer-rf:
    type: stdio
    enabled: true
    cmd: uv
    args:
      - run
      - --directory
      - /chemin/absolu/vers/mcp-hamradio-elmer
      - server.py
    env_keys: []
```

> **Note :** L'option `--directory` de `uv` est nécessaire car le paramètre `working_dir` de Goose est ignoré et supprimé au lancement.

## Utilisation

Une fois configuré, vous pouvez demander à votre LLM :
- "Aide-moi à concevoir un filtre passe-bas pour 7 MHz."
- "Quelle est la réactance d'une bobine de 10uH à 14 MHz ?"
- "Si j'ai 100W, combien cela fait-il en dBm ?"
- "Elmer, aide-moi à réviser pour l'examen radioamateur." (Utilisera la ressource `syllabus`)
- "Active le mode Elmer pour m'apprendre les circuits résonants." (Utilisera le `socratic_prompt`)
