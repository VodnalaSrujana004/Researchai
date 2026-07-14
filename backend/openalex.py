import requests

BASE_URL = "https://api.openalex.org/works"


def search_similar_papers(query):
    response = requests.get(
        BASE_URL,
        params={
            "search": query,
            "per-page": 5,
        },
        timeout=30,
    )

    data = response.json()

    papers = []

    for work in data.get("results", []):

        authors = ", ".join(
            author["author"]["display_name"]
            for author in work.get("authorships", [])[:3]
        )

        papers.append(
            {
                "title": work.get("display_name"),
                "year": work.get("publication_year"),
                "authors": authors,
                "url": work.get("primary_location", {})
                .get("landing_page_url")
                or work.get("ids", {}).get("doi"),
            }
        )

    return papers