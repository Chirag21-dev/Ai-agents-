@app.route("/db")
def database():

    try:
        raise ConnectionError("Database connection refused")

    except Exception as e:
        logger.error(e)

        return "Database Error",500
