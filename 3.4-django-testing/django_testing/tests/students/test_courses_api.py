import pytest
from django.urls import reverse
from rest_framework import status

from students.models import Course


@pytest.mark.django_db
class TestCoursesAPI:

    # ---------- 2.1 Список курсов ----------

    def test_get_courses_list(self, api_client, course_factory):
        courses = course_factory(_quantity=5)

        response = api_client.get('/api/v1/courses/')

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data) == 5
        # данные в ответе соответствуют созданным
        response_names = {course['name'] for course in response.data}
        expected_names = {course.name for course in courses}
        assert response_names == expected_names

    # ---------- 2.2 Детали курса ----------

    def test_get_course_detail(self, api_client, course_factory):
        course = course_factory(name='Django Testing')

        response = api_client.get(f'/api/v1/courses/{course.id}/')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['id'] == course.id
        assert response.data['name'] == course.name

    def test_get_course_not_found(self, api_client):
        response = api_client.get('/api/v1/courses/999/')

        assert response.status_code == status.HTTP_404_NOT_FOUND

    # ---------- 2.3 Фильтрация ----------

    def test_filter_course_by_id(self, api_client, course_factory):
        courses = course_factory(_quantity=5)
        target = courses[2]

        response = api_client.get('/api/v1/courses/', {'id': target.id})

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data) == 1
        assert response.data[0]['id'] == target.id

    @pytest.mark.parametrize('search_name, expected_count', [
        ('Python', 2),        # "Python" и "Python Advanced"
        ('Java', 1),
        ('Ruby', 0),          # ничего не найдено
    ])
    def test_filter_course_by_name(self, api_client, course_factory,
                                   search_name, expected_count):
        course_factory(name='Python')
        course_factory(name='Java')
        course_factory(name='Python Advanced')

        response = api_client.get('/api/v1/courses/', {'name': search_name})

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data) == expected_count
        for course in response.data:
            assert search_name in course['name']

    # ---------- 2.4 Создание ----------

    def test_create_course(self, api_client):
        payload = {'name': 'Новый курс', 'students': []}

        response = api_client.post('/api/v1/courses/', payload, format='json')

        assert response.status_code == status.HTTP_201_CREATED
        # курс создался в базе
        course = Course.objects.get(id=response.data['id'])
        assert course.name == 'Новый курс'

    def test_create_course_invalid(self, api_client):
        payload = {'students': []}  # без name

        response = api_client.post('/api/v1/courses/', payload, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST

    # ---------- 2.5 Обновление ----------

    def test_update_course(self, api_client, course_factory):
        course = course_factory(name='Старое название')
        payload = {'name': 'Обновлённое название', 'students': []}

        response = api_client.put(f'/api/v1/courses/{course.id}/',
                                  payload, format='json')

        assert response.status_code == status.HTTP_200_OK
        course.refresh_from_db()
        assert course.name == 'Обновлённое название'

    # ---------- 2.6 Удаление ----------

    def test_delete_course(self, api_client, course_factory):
        course = course_factory()

        response = api_client.delete(f'/api/v1/courses/{course.id}/')

        assert response.status_code == status.HTTP_204_NO_CONTENT
        assert not Course.objects.filter(id=course.id).exists()

    def test_delete_course_not_found(self, api_client):
        response = api_client.delete('/api/v1/courses/999/')

        assert response.status_code == status.HTTP_404_NOT_FOUND
