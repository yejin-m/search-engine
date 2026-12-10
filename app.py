from flask import Flask, render_template, request
from search import search_pages

app = Flask(__name__)

# Display the homepage with the search form
@app.route("/")
def home():
    return render_template("index.html")

# Handle search requests and display the results
@app.route("/search")
def search():
    query = request.args.get("q", "") # from the URL parameter "q"
    results = search_pages(query)

    return render_template(
        "results.html",
        results=results,
        query=query
    )


if __name__ == "__main__":
    app.run(debug=True)
