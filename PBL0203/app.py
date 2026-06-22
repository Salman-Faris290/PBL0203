from flask import Flask, render_template_string
import pandas as pd

app = Flask(__name__)

HTML_TEMPLATE = """
<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>PBL0203 - Student Performance</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 30px; background: #f5f7fb; }
    .card { background: white; padding: 24px; border-radius: 12px; box-shadow: 0 4px 18px rgba(0,0,0,.08); }
    h1 { margin-top: 0; color: #1f4aa8; }
    .meta { margin: 10px 0 20px; color: #444; line-height: 1.6; }
    table { width: 100%; border-collapse: collapse; font-size: 14px; }
    th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
    th { background: #1f4aa8; color: white; }
    tr:nth-child(even) { background: #f9fbff; }
    .stats { display: flex; gap: 12px; margin: 16px 0 20px; flex-wrap: wrap; }
    .box { background: #eef4ff; padding: 14px 16px; border-radius: 10px; min-width: 180px; }
    .box strong { display: block; font-size: 20px; color: #1f4aa8; }
  </style>
</head>
<body>
  <div class="card">
    <h1>Dataset Student Performance</h1>
    <div class="meta">
      <div><b>Sumber:</b> Kaggle - Student Performance Dataset</div>
      <div><b>Route:</b> /pbl0203</div>
      <div><b>Framework:</b> Flask</div>
    </div>

    <div class="stats">
      <div class="box"><strong>{{ total }}</strong> Total Data</div>
      <div class="box"><strong>{{ avg_math }}</strong> Rata-rata Math</div>
      <div class="box"><strong>{{ avg_reading }}</strong> Rata-rata Reading</div>
    </div>

    {{ table|safe }}
  </div>
</body>
</html>
"""

@app.route("/pbl0203")
def pbl0203():
    df = pd.read_csv("students_performance.csv")
    table = df.to_html(index=False, classes="data", border=0)
    return render_template_string(
        HTML_TEMPLATE,
        table=table,
        total=len(df),
        avg_math=f"{df['math_score'].mean():.1f}",
        avg_reading=f"{df['reading_score'].mean():.1f}",
    )

if __name__ == "__main__":
    app.run(debug=True, port=5000)