import database as db


# Jako redaktor chcę przypisać recenzentów do zgłoszonego czasopisma.
def wyslij_zaproszenia_do_recenzji(recenzent_ids:list[int], paperId:int):
    for recenzent_id in recenzent_ids:
        db.review.create(paperId, recenzent_id, "") #status='requested'


# Jako recenzent chcę zobaczyć czasopisma do których recenzji zostałem zaproszony
def pobierz_czasopisma_z_zaproszeniem(recenzent_id:int) -> list[int]:
    all_review_ids = db.review.readOf(autor_id=recenzent_id)
    if not all_review_ids: return []
    reviews = db.review.read(all_review_ids, content=False, autor_id=False)
    return [r[1] for r in reviews if r[2] == 'requested']


# Jako recenzent chcę zaakceptować lub odrzucić zaproszenie do recenzji.
def zaakceptuj_zaproszenie(reviewId:int):
    db.review.update(id=reviewId, newStatus='in_progress')
def odrzuc_zaproszenie(reviewId:int):
    db.review.update(id=reviewId, newStatus='rejected')


# Jako recenzent chcę widzieć czasopisma, do których jestem przydzielony.
def pobierz_recenzowane_czasopisma(recenzent_id) -> list[str]:
    ids = db.review.readOf(autor_id=recenzent_id)
    if not ids: return []
    reviewsText = db.review.read(ids, paper_id=False, autor_id=False, status=False)
    return [r[1] for r in reviewsText]


# Jako recenzent chcę edytować moją recenzję.
def pobierz_recenzje(reviewId:int) -> str:
    r = db.review.read([reviewId], paper_id=False, autor_id=False, status=False)
    if not r: raise Exception("Recenzent nie jest przypisany do czasopisma")
    return r[0][1]  
def zapisz_recenzje(reviewId:int, newText:str):
    statusCode = db.review.update(reviewId, newContent=newText)
    if statusCode != db.statusCode.SUCCESS: raise Exception("Zapis się nie udał")


# Jako recenzent chcę usunąć moją recenzję.
def usun_recenzje(reviewId:int):
    db.review.delete(reviewId)
