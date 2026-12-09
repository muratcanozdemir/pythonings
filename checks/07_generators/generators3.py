def test_reads_only_what_it_needs(ex):
    def log():
        yield "INFO start\n"
        yield "ERROR disk\n"
        yield "ERROR net\n"
        raise AssertionError("read further than necessary")

    assert ex.first_errors(log(), 2) == ["disk", "net"]
