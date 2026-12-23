
from flask import Flask, render_template, request, redirect  # pyright: ignore[reportMissingImports]

app = Flask(__name__)

contacts = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        name = request.form.get("name")
        phone = request.form.get("phone")
        email = request.form.get("email")

        contact = {
            "id": len(contacts) + 1,
            "name": name,
            "phone": phone,
            "email": email
        }

        contacts.append(contact)
        return redirect("/")

    search = request.args.get("search", "")

    filtered_contacts = []

    for contact in contacts:
        if search.lower() in contact["name"].lower():
            filtered_contacts.append(contact)

    return render_template(
        "index.html",
        contacts=filtered_contacts,
        search=search,
        total_contacts=len(contacts)
)


@app.route("/delete/<int:contact_id>")
def delete_contact(contact_id):

    for contact in contacts:
        if contact["id"] == contact_id:
            contacts.remove(contact)
            break

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
