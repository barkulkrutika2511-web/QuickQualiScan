
import json
import random

PAGE = """<!doctype html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>QuickQualiScan</title>
<style>
body {
    font-family: sans-serif;
    max-width: 420px;
    margin: 20px auto;
    padding: 0 12px;
    text-align: center;
}
img {
    max-width: 100%;
    border-radius: 8px;
    margin: 10px 0;
}
button {
    padding: 10px 18px;
    font-size: 16px;
}
#r {
    font-size: 20px;
    margin-top: 14px;
}
</style>
</head>
<body>

<h2>QuickQualiScan</h2>
<p>Food / clothes quality check</p>

<input type="file" id="f" accept="image/*">
<br>
<img id="p" style="display:none">

<button onclick="scan()">Scan</button>
<div id="r"></div>

<script>
document.getElementById('f').onchange = e => {
    const p = document.getElementById('p');
    p.src = URL.createObjectURL(e.target.files[0]);
    p.style.display = 'block';
};

async function scan() {
    const d = await (await fetch('?scan=1')).json();
    document.getElementById('r').innerText =
        d.quality + ' (' + d.score + '/100)\n' + d.note;
}
</script>

</body>
</html>"""

def lambda_handler(event, context):
    q = event.get("queryStringParameters") or {}

    if "scan" in q:
        score = random.randint(60, 95)
        body = {
            "quality": "Good" if score >= 75 else "Average",
            "score": score,
            "note": "Demo result. AI check coming soon."
        }

        return {
            "statusCode": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(body)
        }

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "text/html; charset=utf-8"
        },
        "body": PAGE
    }
