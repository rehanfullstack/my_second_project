def http_error(status):
    match status:
        case 400:
            return "Bad request"
        case 404:
            return "Bad request"
        case 418:
            return "Bad request"
        case _:
            return"Something wrong with your internect"
        
print(http_error(200))
print(http_error(4000))
