import database as db

# Jako autor chcę zgłosić czasopismo.
def zglos_czasopismo(autorId:int, text:str):
    id, code = db.paper.create(autorId, text)
    if code != db.statusCode.SUCCESS: raise Exception("czasopisma nie można dodać")
    return id

# Jako autor chcę widzieć aktualny status mojego czasopisma, aby wiedzieć, na jakim etapie procesu recenzowania się znajduje.
def uzystaj_status(paperId:int) -> str:
    l = db.paper.read([paperId], content=False, autor_id=False)
    if not l: raise Exception("nie ma czasopisma")
    return l[0][1]

# Jako autor chcę edytować moje czasopismo.
def pobiesz_czasopimo(paperId:int) -> str:
    l = db.paper.read([paperId], autor_id=False, status=False)
    if not l: return None # raise Exception("nie ma czasopisma")
    return l[0][1]
def zapisz_czasopimo(paperId:int, newText:str):
    code = db.paper.update(paperId, newContent=newText)
    if code != db.statusCode.SUCCESS: raise Exception("zapis nie udany")

# Jako autor chcę wycofać zgłoszone czasopismo, aby zrezygnować z procesu recenzowania.
def wycofaj_zgłoszenie(paperId:int):
    status = uzystaj_status(paperId)
    if status != "pending": raise Exception("pismo zostało zrecenzowanie")
    db.paper.delete(paperId)

# Jako autor chcę zobaczyć recenzje mojego czasopisma.
def uzystaj_recenzje(paperId:int) -> list[str]:
    ids = db.review.readOf(paper_id=paperId)
    reviesText = db.review.read(ids, paper_id=False, autor_id=False)
    return [i[1] for i in reviesText]