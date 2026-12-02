from app import services
from unittest.mock import patch



def test_get_student():
    with patch("app.services.db.get_student") as mock_get:
        mock_get.return_value = {
            "id": 1,
            "name": "Tom",
            "age": 20,
            "score": 90
        }

        result = services.get_student(1)

        assert result["name"] == "Tom"
        mock_get.assert_called_once_with(1)


def test_get_all_students():
    with patch("app.services.db.get_all_students") as mock_all:
        mock_all.return_value = [
            {"id": 1, "name": "Tom", "age": 20, "score": 90},
            {"id": 2, "name": "Jerry", "age": 21, "score": 95}
        ]

        result = services.get_all_students()

        assert len(result) == 2
        assert result[0]["name"] == "Tom"
        assert result[1]["name"] == "Jerry"

        mock_all.assert_called_once_with()


def test_update_student_failed():
    with patch("app.services.db.update_student") as mock_update:
        with patch("app.services.db.get_student") as mock_get:

            mock_update.return_value = False

            result = services.update_student(
                1, "Tom", 20, 90
            )

            assert result is None

            mock_update.assert_called_once_with(
                1, "Tom", 20, 90
            )

            mock_get.assert_not_called()


def test_update_student_success():
    with patch("app.services.db.update_student") as mock_update:
        with patch("app.services.db.get_student") as mock_get:

            mock_update.return_value = True

            mock_get.return_value = {
                "id": 1,
                "name": "Tom",
                "age": 20,
                "score": 90
            }

            result = services.update_student(
                1, "Tom", 20, 90
            )

            assert result["name"] == "Tom"

            mock_update.assert_called_once_with(
                1, "Tom", 20, 90
            )

            mock_get.assert_called_once_with(1)

def test_create_student():
    with patch("app.services.db.insert_student") as mock_insert:
        mock_insert.return_value = 5

        result = services.create_student(
            "Tom", 20, 90
        )

        assert result == 5

        mock_insert.assert_called_once_with(
            "Tom", 20, 90
        )
    mock_insert.assert_called_once_with(
        "Tom", 20, 90
    )


def test_delete_student():
    with patch("app.services.db.delete_student") as mock_delete:
        mock_delete.return_value = True

        result = services.delete_student(1)

        assert result is True

        mock_delete.assert_called_once_with(1)

def test_delete_student_failed():
    with patch("app.services.db.delete_student") as mock_delete:
        mock_delete.return_value = False

        result = services.delete_student(1)

        assert result is False

        mock_delete.assert_called_once_with(1)

def test_patch_student_success():
    with patch("app.services.db.patch_student") as mock_patch:
        with patch("app.services.db.get_student") as mock_get:

            mock_patch.return_value = True

            mock_get.return_value = {
                "id": 1,
                "name": "Tom",
                "age": 20,
                "score": 95
            }

            result = services.patch_student(
                1, {"score": 95}
            )

            assert result["score"] == 95

            mock_patch.assert_called_once_with(
                1, {"score": 95}
            )

            mock_get.assert_called_once_with(1)

def test_patch_student_failed():
    with patch("app.services.db.patch_student") as mock_patch:
        with patch("app.services.db.get_student") as mock_get:

            mock_patch.return_value = False

            result = services.patch_student(
                1, {"score": 95}
            )

            assert result is None

            mock_patch.assert_called_once_with(
                1, {"score": 95}
            )

            mock_get.assert_not_called()

def test_get_average_score():
    with patch("app.services.db.get_average_score") as mock_avg:
        mock_avg.return_value = 85.5

        result = services.get_average_score()

        assert result == 85.5

        mock_avg.assert_called_once_with()


def test_get_top_students():
    with patch("app.services.db.get_top_students") as mock_top:
        mock_top.return_value = [
            {"name": "Tom", "score": 95},
            {"name": "Jerry", "score": 90}
        ]

        result = services.get_top_students(2)

        assert len(result) == 2
        assert result[0]["name"] == "Tom"
        assert result[0]["score"] == 95

        mock_top.assert_called_once_with(2)


def test_get_score():
    with patch("app.services.db.get_score") as mock_score:
        mock_score.return_value = [
            {"name": "Tom", "score": 95},
            {"name": "Jerry", "score": 90}
        ]

        result = services.get_score(80)

        assert len(result) == 2
        assert result[0]["name"] == "Tom"
        assert result[0]["score"] == 95

        mock_score.assert_called_once_with(80)