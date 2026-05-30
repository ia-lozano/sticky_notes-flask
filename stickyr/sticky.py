from flask import Blueprint, render_template, request, redirect, url_for
from . models import Note
from stickyr import db

bp = Blueprint('notes', __name__, url_prefix='/notes')

#/notes/notes doesn't look good
@bp.route('/')
def index():
    notes = Note.query.all()
    return render_template('notes/index.html', notes=notes)

@bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        title = request.form['title']
        note = request.form['note']

        sticky_note = Note(title, note)
        db.session.add(sticky_note)
        db.session.commit()
        return redirect(url_for('notes.index'))
    return render_template('notes/create.html')

def get_note(id):
    note = Note.query.get_or_404(id)
    return note

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    sticky_note = get_note(id)
    if request.method == 'POST':
        sticky_note.title = request.form['title']
        sticky_note.note = request.form['note']
        db.session.commit()
        return redirect(url_for('notes.index'))
    
    return render_template('notes/edit.html', sticky_note=sticky_note)

@bp.route('/delete/<int:id>', methods=['GET', 'POST'])
def delete(id):
    sticky_note = get_note(id)
    db.session.delete(sticky_note)
    db.session.commit()
    return redirect(url_for('notes.index'))

