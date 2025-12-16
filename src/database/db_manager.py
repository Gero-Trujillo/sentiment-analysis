class DbManager:
    def __init__(self, db_path):
        import sqlite3
        self.connection = sqlite3.connect(db_path)
        self.cursor = self.connection.cursor()

    def create_comments_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY,
                comment TEXT NOT NULL,
                sentiment TEXT
            )
        ''')
        self.connection.commit()

    def insert_comment(self, comment):
        self.cursor.execute('INSERT INTO comments (comment) VALUES (?)', (comment,))
        self.connection.commit()

    def get_comments(self):
        self.cursor.execute('SELECT * FROM comments')
        return self.cursor.fetchall()

    def update_comment_sentiment(self, comment_id, sentiment):
        self.cursor.execute('UPDATE comments SET sentiment = ? WHERE id = ?', (sentiment, comment_id))
        self.connection.commit()

    def close_connection(self):
        self.connection.close()