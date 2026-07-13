import os

from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash,
    current_app
)

from flask_login import login_required, current_user
from werkzeug.utils import secure_filename

from app import db
from app.forms import DatasetForm
from app.models import Dataset

main = Blueprint("main", __name__)


@main.route("/")
def index():
    return render_template("index.html")


@main.route("/dashboard")
@login_required
def dashboard():

    datasets = Dataset.query.filter_by(user_id=current_user.id).all()

    return render_template(
        "dashboard.html",
        datasets=datasets
    )


@main.route("/add_dataset", methods=["GET", "POST"])
@login_required
def add_dataset():

    form = DatasetForm()

    if form.validate_on_submit():

        fichier = form.file.data

        filename = secure_filename(fichier.filename)

        chemin = os.path.join(
            current_app.config["UPLOAD_FOLDER"],
            filename
        )

        fichier.save(chemin)

        dataset = Dataset(
            name=form.name.data,
            description=form.description.data,
            filename=filename,
            user_id=current_user.id
        )

        db.session.add(dataset)
        db.session.commit()

        flash("Dataset ajouté avec succès.", "success")

        return redirect(url_for("main.dashboard"))

    return render_template(
        "add_dataset.html",
        form=form
    )