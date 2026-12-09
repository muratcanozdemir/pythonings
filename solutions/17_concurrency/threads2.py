from concurrent.futures import ThreadPoolExecutor, as_completed


def fetch_all(urls, fetch):
    results, errors = {}, {}
    with ThreadPoolExecutor() as pool:
        futures = {pool.submit(fetch, url): url for url in urls}
        for future in as_completed(futures):
            url = futures[future]
            if error := future.exception():
                errors[url] = error
            else:
                results[url] = future.result()
    return results, errors
