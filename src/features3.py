import database as db


# Jako redaktor chcę przypisać recenzentów do zgłoszonego czasopisma.
def wyslij_zaproszenia_do_recenzji(recenzent_ids:list[int], paperId:int):
    for recenzent_id in recenzent_ids:
        db.review.create(paperId, recenzent_id, "") #status='requested'


# Jako recenzent chcę zobaczyć czasopisma do których recenzji zostałem zaproszony
def pobierz_czasopisma_z_zaproszeniem(recenzent_id:int) -> list[int]:
    all_review_ids = db.review.readOf(autor_id=recenzent_id)
    reviews = db.review.read(ids=all_review_ids, content=False)
    paper_with_invitation_ids = []
    for review in reviews:
        if(review["status"] == 'requested'):
            paper_with_invitation_ids.append(review)
    return paper_with_invitation_ids


# Jako recenzent chcę zaakceptować lub odrzucić zaproszenie do recenzji.
def zaakceptuj_zaproszenie(reviewId:int):
    db.review.update(id=reviewId, newStatus='in_progress')
def odrzuc_zaproszenie(reviewId:int):
    db.review.update(id=reviewId, newStatus='rejected')


# Jako recenzent chcę widzieć czasopisma, do których jestem przydzielony.
def pobierz_recenzowane_czasopisma(recenzent_id) -> list[str]:
    ids = db.review.readOf(autor_id=recenzent_id)
    reviewsText = db.review.read(ids, paper_id=False, autor_id=False)
    return [i["content"] for i in reviewsText]


# Jako recenzent chcę edytować moją recenzję.
def pobierz_recenzje(reviewId:int) -> str:
    r = db.review.read([reviewId], paper_id=False, autor_id=False)
    if not r: raise Exception("Recenzent nie jest przypisany do czasopisma")
    return r[0]["content"]
def zapisz_recenzje(reviewId:int, newText:str):
    statusCode = db.review.update(reviewId, newContent=newText)
    if statusCode != db.statusCode.SUCCESS: raise Exception("Zapis się nie udał")


# Jako recenzent chcę usunąć moją recenzję.
def usun_recenzje(reviewId:int):
    db.review.delete(reviewId)
