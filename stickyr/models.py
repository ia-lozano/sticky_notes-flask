from sqlalchemy import String, Text, Date, Integer, DateTime
from sqlalchemy.orm import mapped_column, Mapped
from datetime import datetime
from stickyr import db

class Note(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    note: Mapped[str] = mapped_column(Text)
    date_created: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

    def __init__(self, title, note):
        self.title = title
        self.note = note

    def __repr__(self):
        return f'<Note: {self.title} : {self.note}>'
    
'''
Test query.
flask --app stickyr shell
from stickyr.models import Note
from stickyr import db
note = Note('testnote', 'note content')
db.session.add(note)
db.session.commit()
Note.query.all()
'''