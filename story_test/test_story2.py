from pytest_bdd import given, when, then, scenarios
import pytest
import database as db
from src import maciej


scenarios("../feature/maciej.feature")


@pytest.fixture(autouse=True)
def setup():
    db.conectTo("mock")
    db.reset()
    yield
    db.remove()


@given("autor ma czasopismo z recenzjami", target_fixture="review_context")
def author_paper_with_reviews():
    author_id = db.user.create("autor", "haslo")[0]
    reviewer_id = db.user.create("recenzent", "haslo")[0]
    paper_id = db.paper.create(author_id, "Artykul")[0]
    db.review.create(paper_id, reviewer_id, "Dobra recenzja")
    db.review.create(paper_id, reviewer_id, "Druga recenzja")
    return paper_id


@when("autor wyswietla recenzentow", target_fixture="reviewer_names")
def display_reviewers(review_context):
    return maciej.uzyskaj_recenzentow(review_context)


@then("widzi liste recenzentow")
def sees_reviewers(reviewer_names):
    assert reviewer_names == ["recenzent"]


@given("autor ma czasopismo do poprawy", target_fixture="paper_to_update")
def author_paper_to_update():
    author_id = db.user.create("autor", "haslo")[0]
    reviewer_id = db.user.create("recenzent", "haslo")[0]
    paper_id = db.paper.create(author_id, "Pierwsza wersja")[0]
    db.review.create(paper_id, reviewer_id, "Doprecyzuj wnioski")
    return paper_id


@when("autor poprawia czasopismo", target_fixture="updated_paper")
def update_paper(paper_to_update):
    maciej.popraw_czasopismo(paper_to_update, "Poprawiona wersja")
    return paper_to_update


@then("zapisana jest poprawiona tresc")
def sees_updated_paper(updated_paper):
    assert db.paper.read([updated_paper])[0][1] == "Poprawiona wersja"


@given("autor ma czasopismo do usuniecia", target_fixture="paper_to_delete")
def author_paper_to_delete():
    author_id = db.user.create("autor", "haslo")[0]
    reviewer_id = db.user.create("recenzent", "haslo")[0]
    paper_id = db.paper.create(author_id, "Do usuniecia")[0]
    db.review.create(paper_id, reviewer_id, "Recenzja")
    return paper_id


@when("autor usuwa czasopismo")
def delete_paper(paper_to_delete):
    maciej.usun_czasopismo(paper_to_delete)


@then("czasopismo i jego recenzje sa usuniete")
def paper_and_reviews_are_deleted(paper_to_delete):
    assert db.paper.read([paper_to_delete]) == []
    assert db.review.readOf(paper_id=paper_to_delete) == []


@given("uzytkownik i czasopisma roznych autorow", target_fixture="papers_context")
def users_with_papers():
    user_id = db.user.create("uzytkownik", "haslo")[0]
    other_author_id = db.user.create("inny", "haslo")[0]
    db.paper.create(user_id, "Moje czasopismo")
    other_paper_id = db.paper.create(other_author_id, "Czasopismo innej osoby")[0]
    return user_id, other_paper_id


@when("uzytkownik wyswietla cudze czasopisma", target_fixture="other_papers")
def display_other_papers(papers_context):
    return maciej.uzyskaj_czasopisma_innych(papers_context[0])


@then("widzi tylko czasopisma innych autorow")
def sees_only_other_papers(papers_context, other_papers):
    assert other_papers == [(papers_context[1], "Czasopismo innej osoby")]


@given("uzytkownik ma dostep do cudzego czasopisma z recenzja", target_fixture="external_paper")
def other_users_paper_with_review():
    user_id = db.user.create("uzytkownik", "haslo")[0]
    other_author_id = db.user.create("inny", "haslo")[0]
    reviewer_id = db.user.create("recenzent", "haslo")[0]
    paper_id = db.paper.create(other_author_id, "Cudze czasopismo")[0]
    db.review.create(paper_id, reviewer_id, "Warto poprawic wnioski")
    return paper_id, user_id


@when("uzytkownik wyswietla recenzje cudzego czasopisma", target_fixture="other_reviews")
def display_other_reviews(external_paper):
    paper_id, user_id = external_paper
    return maciej.uzyskaj_recenzje_innych(paper_id, user_id)


@then("widzi recenzje cudzego czasopisma")
def sees_other_reviews(other_reviews):
    assert other_reviews == ["Warto poprawic wnioski"]
