from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")    # python
    def test_cities_of_country() -> None:
        """
        Verify /countries/{country}/cities returns a non-empty list of city names
        for an existing country. The test first obtains the list of countries,
        selects the first one and then requests its cities. Edge cases covered:
        - Empty countries list (will fail the test)
        - Cities list items must be non-empty strings
        """
        # Get list of countries and ensure we have at least one
        resp_countries = client.get("/countries")
        assert resp_countries.status_code == 200
        countries = resp_countries.json()
        assert isinstance(countries, list)
        assert len(countries) > 0
    
        # Choose the first country and request its cities
        country = countries[0]
        resp_cities = client.get(f"/countries/{country}/cities")
        assert resp_cities.status_code == 200
        cities = resp_cities.json()
    
        # Validate the cities response shape and contents
        assert isinstance(cities, list)
        from main import app, data
        from fastapi.testclient import TestClient

        client = TestClient(app)


        def test_root() -> None:
            """GET / should redirect to the docs; TestClient follows redirects so we
            expect a 200 response for the docs page."""
            response = client.get("/")
            assert response.status_code == 200


        def test_cities_of_country() -> None:
            """
            Verify /countries/{country}/cities returns a non-empty list of city names
            for an existing country.
            """
            resp_countries = client.get("/countries")
            assert resp_countries.status_code == 200
            countries = resp_countries.json()
            assert isinstance(countries, list)
            assert len(countries) > 0

            country = countries[0]
            resp_cities = client.get(f"/countries/{country}/cities")
            assert resp_cities.status_code == 200
            cities = resp_cities.json()
            assert isinstance(cities, list)
            assert len(cities) > 0
            for c in cities:
                assert isinstance(c, str)
                assert c != ""


        def test_monthly_average_matches_data() -> None:
            """Compare the API response to the in-memory `data` loaded by the app."""
            # Pick a deterministic country/city/month from the loaded data
            country = next(iter(data.keys()))
            city = next(iter(data[country].keys()))
            month = next(iter(data[country][city].keys()))

            resp = client.get(f"/countries/{country}/{city}/{month}")
            assert resp.status_code == 200
            assert resp.json() == data[country][city][month]


        def test_missing_country_returns_500() -> None:
            """Requesting cities for a non-existent country currently raises KeyError -> 500."""
            resp = client.get("/countries/ThisCountryDoesNotExist/cities")
            assert resp.status_code == 500


        def test_missing_month_returns_500_for_existing_city() -> None:
            """Requesting a non-existent month for a valid country/city should 500."""
            country = next(iter(data.keys()))
            city = next(iter(data[country].keys()))
            missing_month = "nonexistent-month-xyz-123"
            resp = client.get(f"/countries/{country}/{city}/{missing_month}")
            assert resp.status_code == 500


        def test_countries() -> None:
            response = client.get("/countries")
            assert response.status_code == 200
            assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]