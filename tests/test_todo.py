def test_delete_existing_todo_returns_message(client):
    created = client.post("/todo", json={"todo": "write tests", "due_date": "today"})
    assert created.status_code == 200
    todo_id = created.json()["id"]

    response = client.delete(f"/todo/{todo_id}")

    assert response.status_code == 200
    assert response.json() == {"message": "Successfully Deleted"}


def test_delete_missing_todo_returns_404(client):
    response = client.delete("/todo/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "This todo is not found"}


def test_delete_twice_returns_404_the_second_time(client):
    todo_id = client.post("/todo", json={"todo": "once", "due_date": "now"}).json()["id"]
    assert client.delete(f"/todo/{todo_id}").status_code == 200

    response = client.delete(f"/todo/{todo_id}")

    assert response.status_code == 404
