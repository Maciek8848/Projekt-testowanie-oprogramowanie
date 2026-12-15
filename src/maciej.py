import database as db


# Jako autor chcę zobaczyć recenzentów mojego czasopisma.
def uzyskaj_recenzentow(paperId: int) -> list[str]:
    papers = db.paper.read([paperId], content=False, autor_id=False, status=False)
    if not papers:
        raise Exception("nie ma czasopisma")

    review_ids = db.review.readOf(paper_id=paperId)
    reviews = db.review.read(review_ids, content=False, paper_id=False)
    reviewer_ids = list(dict.fromkeys(review[1] for review in reviews))
    reviewers = db.user.read(reviewer_ids, login=False)
    reviewer_names = {reviewer[0]: reviewer[1] for reviewer in reviewers}
    return [reviewer_names[reviewer_id] for reviewer_id in reviewer_ids]


# Jako autor chcę poprawić czasopismo na podstawie otrzymanych recenzji.
def popraw_czasopismo(paperId: int, newText: str) -> None:
    code = db.paper.update(paperId, newContent=newText)
    if code != db.statusCode.SUCCESS:
        raise Exception("zapis nieudany")


# Jako autor chcę usunąć moje czasopismo.
def usun_czasopismo(paperId: int) -> None:
    code = db.paper.delete(paperId)
    if code != db.statusCode.SUCCESS:
        raise Exception("czasopisma nie można usunąć")


# Jako użytkownik chcę widzieć czasopisma innych osób.
def uzyskaj_czasopisma_innych(autorId: int) -> list[tuple[int, str]]:
    papers = db.paper.read(content=True, autor_id=True, status=False)
    return [
        (paper[0], paper[1])
        for paper in papers
        if paper[2] != autorId
    ]


# Jako użytkownik chcę widzieć recenzje czasopism innych osób.
def uzyskaj_recenzje_innych(paperId: int, autorId: int) -> list[str]:
    papers = db.paper.read([paperId], content=False, status=False)
    if not papers:
        raise Exception("nie ma czasopisma")
    if papers[0][1] == autorId:
        raise Exception("to jest twoje czasopismo")

    review_ids = db.review.readOf(paper_id=paperId)
    reviews = db.review.read(review_ids, paper_id=False, autor_id=False)
    return [review[1] for review in reviews]