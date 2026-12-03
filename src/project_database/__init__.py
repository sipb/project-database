import os
import secrets

from flask import Flask, Response, redirect, request, send_from_directory

from .routes import (
    addproject,
    approveproject,
    confirmproject,
    editproject,
    faq,
    performaddproject,
    performapproveproject,
    performconfirmproject,
    performeditproject,
    performrollback,
    projecthistory,
    projectjson,
    projectlist,
)
from .services import sendreminders as sendreminders
from .utils import templateutils

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY")
# this is only used for debugging
if app.config["SECRET_KEY"] is None:
    app.config["SECRET_KEY"] = secrets.token_hex(32)


@app.route("/templates/<path:filename>")
def route_static_templates(filename):
    return send_from_directory(templateutils.TEMPLATES_DIR, filename)


@app.route("/addproject")
def route_addproject():
    return Response(addproject.view(), mimetype="text/html")


@app.route("/approveproject")
def route_approveproject():
    return Response(approveproject.view(request.values), mimetype="text/html")


@app.route("/confirmproject")
def route_confirmproject():
    return Response(confirmproject.view(request.values), mimetype="text/html")


@app.route("/editproject")
def route_editproject():
    return Response(editproject.view(request.values), mimetype="text/html")


@app.route("/faq")
def route_faq():
    return Response(faq.view(), mimetype="text/html")


@app.route("/performaddproject", methods=["POST"])
def route_performaddproject():
    return Response(performaddproject.view(request.values), mimetype="text/html")


@app.route("/performapproveproject", methods=["POST"])
def route_performapproveproject():
    return Response(performapproveproject.view(request.values), mimetype="text/html")


@app.route("/performconfirmproject", methods=["POST"])
def route_performconfirmproject():
    return Response(performconfirmproject.view(request.values), mimetype="text/html")


@app.route("/performeditproject", methods=["POST"])
def route_performeditproject():
    return Response(performeditproject.view(request.values), mimetype="text/html")


@app.route("/performrollback", methods=["POST"])
def route_performrollback():
    return Response(performrollback.view(request.values), mimetype="text/html")


@app.route("/projecthistory")
def route_projecthistory():
    return Response(projecthistory.view(request.values), mimetype="text/html")


@app.route("/projectjson")
def route_projectjson():
    return Response(projectjson.view(), mimetype="application/json")


@app.route("/projectlist")
def route_projectlist():
    print(request.values)
    return Response(projectlist.view(request.values), mimetype="text/html")


@app.route("/")
def route_index():
    return route_projectlist()


@app.route("/hlogin")
def route_login():
    return redirect("/")


@app.route("/hlogout")
def route_logout():
    return redirect("/")


def main():
    """Run the dev server"""
    app.run(debug=True)
