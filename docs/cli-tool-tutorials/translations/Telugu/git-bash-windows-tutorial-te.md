[![ఓపెన్ సోర్స్ ప్రేమ](https://badges.frapsoft.com/os/v1/open-source.svg?v=103)](https://github.com/ellerbrock/open-source-badges/)
[<img align="right" width="150" src="https://firstcontributions.github.io/assets/gui-tool-tutorials/github-desktop-old-version-tutorial/join-slack-team.png">](https://join.slack.com/t/firstcontributors/shared_invite/zt-1hg51qkgm-Xc7HxhsiPYNN3ofX2_I8FA)
[![లైసెన్స్: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![ఓపెన్ సోర్స్ సహాయకులు](https://www.codetriage.com/roshanjossey/first-contributions/badges/users.svg)](https://www.codetriage.com/roshanjossey/first-contributions)

# మొదటి సహకారాలు

| <img alt="Git Bash" src="https://cdn.icon-icons.com/icons2/2699/PNG/512/git_scm_logo_icon_170096.png" width="200"> | Git Bash ఎడిషన్ |
| ------------------------------------------------------------------------------------------------------------------ | ---------------- |

మొదటిసారి ఏదైనా చేయడం ఎప్పుడూ కష్టంగానే ఉంటుంది. ముఖ్యంగా ఇతరులతో కలిసి పనిచేసేటప్పుడు తప్పులు చేయడం కొంత అసౌకర్యంగా అనిపించవచ్చు. కానీ ఓపెన్ సోర్స్ అంటే పరస్పర సహకారం మరియు కలిసి పనిచేయడం. కొత్త కంట్రిబ్యూటర్లు మొదటిసారి నేర్చుకుని తమ సహకారాన్ని అందించే ప్రక్రియను సులభతరం చేయాలని మేము కోరుకున్నాము.

వ్యాసాలు చదవడం మరియు ట్యుటోరియల్ వీడియోలు చూడటం ఉపయోగకరంగా ఉండవచ్చు, కానీ తప్పులు చేస్తామనే భయం లేకుండా స్వయంగా ప్రయత్నించి నేర్చుకోవడం కంటే మెరుగైనది ఏదీ లేదు. ప్రారంభకులు తమ మొదటి సహకారాన్ని అందించడానికి స్పష్టమైన మరియు సరళమైన మార్గదర్శకాన్ని అందించడమే ఈ ప్రాజెక్ట్ లక్ష్యం. గుర్తుంచుకోండి: మీరు ఎంత ప్రశాంతంగా ఉంటే అంత వేగంగా నేర్చుకుంటారు. మీరు మీ మొదటి సహకారాన్ని అందించాలనుకుంటే, కింది దశలను అనుసరించండి. ఇది చాలా సరదాగా ఉంటుందని మేము హామీ ఇస్తున్నాము!

మీ Windows కంప్యూటర్‌లో ఇంకా Git Bash ఇన్‌స్టాల్ చేయకపోతే, [ఇక్కడ క్లిక్ చేసి ఇన్‌స్టాల్ చేసుకోండి](https://git-scm.com/download/win).

<img align="right" width="300" src="https://firstcontributions.github.io/assets/gui-tool-tutorials/github-desktop-tutorial/fork.png" alt="ఈ రిపోజిటరీని ఫోర్క్ చేయండి" />

## ఈ రిపోజిటరీని Fork చేయండి

ఈ పేజీ కుడి ఎగువ మూలలో ఉన్న "Fork" బటన్‌పై క్లిక్ చేయండి. ఇది మీ GitHub ఖాతాలో ఈ రిపోజిటరీకి ఒక కాపీని సృష్టిస్తుంది.

## ఈ రిపోజిటరీని Clone చేయండి

ఇప్పుడు ఈ రిపోజిటరీని మీ స్థానిక కంప్యూటర్‌లోకి Clone చేయండి.

**ముఖ్యమైనది: అసలు రిపోజిటరీని Clone చేయవద్దు. మీ స్వంత Fork పేజీకి వెళ్లి అక్కడి నుంచి Clone చేయండి.**

"Code" పై క్లిక్ చేసి, కనిపించే లింక్‌ను కాపీ చేయండి.

<img src="https://firstcontributions.github.io/assets/cli-tool-tutorials/git-bash-windows-tutorial/gb-clone-1.png" alt="లింక్‌ను కాపీ చేయండి" />

మీరు ఇప్పుడే డౌన్‌లోడ్ చేసిన Git Bash అప్లికేషన్‌ను తెరవండి. మీరు Windowsలో ఉంటే, అది కింది చిత్రంలా కనిపించాలి.

<img src="https://firstcontributions.github.io/assets/cli-tool-tutorials/git-bash-windows-tutorial/gb-terminal-1.png" alt="Git Bash టెర్మినల్‌ను తెరవండి" />

మీరు ప్రాజెక్ట్‌ను సేవ్ చేయాలనుకుంటున్న ఫోల్డర్‌లోకి వెళ్లడానికి కింది కమాండ్‌ను ఉపయోగించండి:

```bash
cd <folder>
```

<img src="https://firstcontributions.github.io/assets/cli-tool-tutorials/git-bash-windows-tutorial/gb-terminal-2.png" alt="ఫోల్డర్‌లోకి వెళ్లండి" />

మీరు ఇప్పుడే కాపీ చేసిన లింక్‌ను ఉపయోగించి రిపోజిటరీని Clone చేయడానికి కింది కమాండ్‌ను అమలు చేయండి:

```bash
git clone <repo-url>
```

<img src="https://firstcontributions.github.io/assets/cli-tool-tutorials/git-bash-windows-tutorial/gb-clone-2.png" alt="రిపోజిటరీని Clone చేయండి" />

ఆ డైరెక్టరీలోకి వెళ్లి, మార్పులు చేయడానికి ప్రాజెక్ట్‌ను VS Codeలో తెరవండి.

<img src="https://firstcontributions.github.io/assets/cli-tool-tutorials/git-bash-windows-tutorial/gb-terminal-3.png" alt="కొత్తగా Clone చేసిన రిపోజిటరీలోకి వెళ్లండి" />

## Branchను సృష్టించండి

Branchను సృష్టించి, దానికి మారడానికి కింది కమాండ్‌ను ఉపయోగించండి:

```bash
git checkout -b <branch-name>
```

`<branch-name>` స్థానంలో `add-james-smith` వంటి పేరును ఉపయోగించండి.

<img src="https://firstcontributions.github.io/assets/cli-tool-tutorials/git-bash-windows-tutorial/gb-branch.png" alt="Branchను సృష్టించండి" />

## అవసరమైన మార్పులు చేసి Commit చేయండి

Text editorలో `Contributors.md` ఫైల్‌ను తెరిచి, ఫైల్ చివరి వరకు వెళ్లి మీ పేరును జోడించి, ఫైల్‌ను సేవ్ చేయండి.

ఉదాహరణకు, మీ పేరు James Smith అయితే, కింది విధంగా జోడించండి:

```md
[James Smith](https://github.com/jamessmith)
```

ఫైల్‌లో ఏవైనా మార్పులు ఉన్నాయో లేదో తెలుసుకోవడానికి కింది కమాండ్‌ను అమలు చేయండి:

```bash
git status
```

<img src="https://firstcontributions.github.io/assets/cli-tool-tutorials/git-bash-windows-tutorial/gb-status.png" alt="స్థితిని తనిఖీ చేయండి" />

ఇప్పుడు మీ మార్పులను Commit చేయండి.

ముందుగా మార్పులను Staging Areaకు జోడించండి:

```bash
git add Contributors.md
```

తర్వాత కింది కమాండ్‌తో మార్పులను Commit చేయండి:

```bash
git commit -m "Add your-name to Contributors list"
```

`your-name` స్థానంలో మీ పేరును ఉపయోగించండి.

<img src="https://firstcontributions.github.io/assets/cli-tool-tutorials/git-bash-windows-tutorial/gb-commit.png" alt="మార్పులను Commit చేయండి" />

మీ Commit చరిత్రను నిర్ధారించుకోవడానికి కింది కమాండ్‌ను ఉపయోగించవచ్చు:

```bash
git log --oneline
```

## మీ మార్పులను GitHubకు Push చేయండి

పై దశలను పూర్తి చేసిన తర్వాత, మీ మార్పులను GitHubకు Push చేయడానికి కింది కమాండ్‌ను ఉపయోగించండి:

```bash
git push origin <branch-name>
```

<img src="https://firstcontributions.github.io/assets/cli-tool-tutorials/git-bash-windows-tutorial/gb-push.png" alt="మార్పులను Push చేయండి" />

## మీ Pull Requestను సమర్పించండి

మీ GitHub రిపోజిటరీ పేజీకి వెళ్లండి. అక్కడ `Compare & pull request` బటన్ కనిపిస్తుంది. దానిపై క్లిక్ చేయండి.

<img src="https://firstcontributions.github.io/assets/gui-tool-tutorials/github-desktop-tutorial/compare-and-pull.png" alt="Pull Requestను సృష్టించండి" />

Pull Requestను సమర్పించడానికి క్లిక్ చేయండి.

<img src="https://firstcontributions.github.io/assets/gui-tool-tutorials/github-desktop-tutorial/submit-pull-request.png" alt="Pull Requestను సమర్పించండి" />

త్వరలోనే మీ మార్పులు సమీక్షించబడి ప్రధాన Branchలో Merge చేయబడతాయి. Merge పూర్తయిన తర్వాత మీకు ఇమెయిల్ ద్వారా నోటిఫికేషన్ వస్తుంది.

## ఇక్కడి నుంచి ఎక్కడికి వెళ్లాలి?

అభినందనలు! మీరు ఇప్పుడే సాధారణమైన `fork → clone → edit → PR` వర్క్‌ఫ్లోను పూర్తి చేశారు. భవిష్యత్తులో ఓపెన్ సోర్స్ ప్రాజెక్ట్‌లలో మీరు తరచుగా ఉపయోగించే విధానం ఇదే!

మీ సహకారాన్ని [వెబ్ యాప్](https://firstcontributions.github.io#social-share) ద్వారా మీ స్నేహితులతో పంచుకోవచ్చు.

మీకు ఏవైనా ప్రశ్నలు ఉంటే లేదా సహాయం కావాలంటే, మా Slack టీమ్‌లో చేరండి: [Slack టీమ్‌లో చేరండి](https://join.slack.com/t/firstcontributors/shared_invite/zt-1hg51qkgm-Xc7HxhsiPYNN3ofX2_I8FA).

### [అదనపు సమాచారం](../additional-material/git_workflow_scenarios/additional-material.md)

## ఇతర సాధనాలను ఉపయోగించే ట్యుటోరియల్స్

[ప్రధాన పేజీకి తిరిగి వెళ్లండి](https://github.com/firstcontributions/first-contributions#tutorials-using-other-tools)
