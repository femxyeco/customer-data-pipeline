from src.etl import load_customers


def test_load_customers(tmp_path):

    test_file = tmp_path / "customers.csv"

    test_file.write_text(
        "customer_id,customer_name,email\n"
        "101,John Smith,john@gmail.com\n"
        "102,Mary Jones,mary@gmail.com\n"
    )

    df = load_customers(test_file) 

    assert len(df) == 2

    assert "customer_id" in df.columns 
