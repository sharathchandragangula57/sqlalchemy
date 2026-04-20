class Config:
    SECRET_KEY = 'dev_secret_key'
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:sharath570@localhost/student_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False