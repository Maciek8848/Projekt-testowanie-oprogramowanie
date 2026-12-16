import database as db

# Jako recenzent chcę widzieć szczegóły zgłoszonego czasopisma.
def szczegoly_czasopisma(paperId:int) -> dict:
    l = db.paper.read([paperId])
    if not l: raise Exception("nie ma czasopisma")
    _, content, autorId, status = l[0]

    autor = db.user.read([autorId], login=False)
    autorName = autor[0][1] if autor else None

    reviewIds = db.review.readOf(paper_id=paperId)
    return {
        "id": paperId,
        "tresc": content,
        "autor_id": autorId,
        "autor": autorName,
        "status": status,
        "liczba_recenzji": len(reviewIds),
    }

# Jako recenzent chcę oznaczyć recenzję jako zakończoną, aby redakcja wiedziała, że moja ocena jest gotowa.
def zakoncz_recenzje(recenzentId:int, reviewId:int):
    l = db.review.read([reviewId], content=False, paper_id=False)
    if not l: raise Exception("nie ma recenzji")
    _, autorId, status = l[0]
    if autorId != recenzentId: raise Exception("to nie jest twoja recenzja")
    if status in ("rejected", "outdated"): raise Exception("tej recenzji nie można zakończyć")
    code = db.review.update(reviewId, newStatus="finished")
    if code != db.statusCode.SUCCESS: raise Exception("nie udało się zakończyć recenzji")

def czy_recenzja_zakonczona(reviewId:int) -> bool:
    l = db.review.read([reviewId], content=False, paper_id=False, autor_id=False)
    if not l: raise Exception("nie ma recenzji")
    return l[0][1] == "finished"

# Jako redaktor chcę podjąć decyzję o akceptacji lub odrzuceniu czasopisma na podstawie recenzji.
def podejmij_decyzje(paperId:int, akceptuj:bool):
    l = db.paper.read([paperId], content=False, autor_id=False)
    if not l: raise Exception("nie ma czasopisma")
    if l[0][1] != "pending": raise Exception("decyzja została już podjęta")

    reviewIds = db.review.readOf(paper_id=paperId)
    statusy = [r[1] for r in db.review.read(reviewIds, content=False, paper_id=False, autor_id=False)]
    # odrzucone zaproszenia i nieaktualne recenzje nie są brane pod uwagę
    statusy = [st for st in statusy if st not in ("rejected", "outdated")]
    if not statusy: raise Exception("czasopismo nie ma recenzji")
    if any(st != "finished" for st in statusy): raise Exception("nie wszystkie recenzje są zakończone")

    code = db.paper.update(paperId, newStatus="approved" if akceptuj else "rejected")
    if code != db.statusCode.SUCCESS: raise Exception("nie udało się zapisać decyzji")

# Jako redaktor chcę zmienić status czasopisma na opublikowane.
def opublikuj(paperId:int):
    l = db.paper.read([paperId], content=False, autor_id=False)
    if not l: raise Exception("nie ma czasopisma")
    if l[0][1] != "approved": raise Exception("można opublikować tylko zaakceptowane czasopismo")
    code = db.paper.update(paperId, newStatus="published")
    if code != db.statusCode.SUCCESS: raise Exception("nie udało się opublikować")
