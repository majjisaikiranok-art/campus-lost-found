from flask import Flask, render_template, request, redirect, url_for
from database import create_table, add_item, get_all_items, search_items
from database import mark_resolved

app = Flask(__name__)

create_table()


@app.route("/")
def home():
    keyword = request.args.get("search", "")

    if keyword:
        items = search_items(keyword)
    else:
        items = get_all_items()

    return render_template("index.html", items=items, keyword=keyword)


@app.route("/report", methods=["GET", "POST"])
def report():

    if request.method == "POST":

        title = request.form["title"]
        description = request.form["description"]
        category = request.form["category"]
        location = request.form["location"]
        date = request.form["date"]
        contact = request.form["contact"]
        status = request.form["status"]

        add_item(
            title, description, category,
            location, date, contact, status
        )

        return redirect(url_for("home"))

    return render_template("report.html")


@app.route("/resolve/<int:item_id>", methods=["POST"])
def resolve(item_id):

    mark_resolved(item_id)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
