from flask import Flask, render_template, request
from process_client import process_one_client
import os
import plotly.graph_objs as go
import plotly.io as pio

DATA_DIR = "data"
CLIENTS_COUNT = 60

app = Flask(__name__)

def plot_category_spend(category_spend):
    if not category_spend:
        return None

    categories = list(category_spend.keys())
    amounts = list(category_spend.values())

    # 🔥 заменили Bar на круговую диаграмму с дыркой
    fig = go.Figure(data=[go.Pie(
        labels=categories,
        values=amounts,
        hole=0.4,  # делаем donut chart
        textinfo="label+percent",
        insidetextorientation="radial"
    )])

    fig.update_layout(
        title="Расходы по категориям",
        legend_title="Категории",
        margin=dict(l=20, r=20, t=30, b=20),
        height=400
    )

    return pio.to_html(fig, full_html=False)

@app.route("/", methods=["GET", "POST"])
def index():
    selected_client = None
    result = None
    category_chart = None
    error = None

    if request.method == "POST":
        try:
            selected_client = int(request.form.get("client_id"))
            tx_file = os.path.join(DATA_DIR, f"client_{selected_client}_transactions_3m.csv")
            tr_file = os.path.join(DATA_DIR, f"client_{selected_client}_transfers_3m.csv")

            if os.path.exists(tx_file) and os.path.exists(tr_file):
                result = process_one_client(selected_client, tx_file, tr_file)
                category_chart = plot_category_spend(result.get("context", {}).get("category_spend", {}))
            else:
                error = f"Файлы для клиента {selected_client} не найдены."
        except Exception as e:
            error = f"Ошибка при обработке клиента: {e}"

    return render_template(
        "index.html",
        clients=range(1, CLIENTS_COUNT+1),
        result=result,
        selected_client=selected_client,
        category_chart=category_chart,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
