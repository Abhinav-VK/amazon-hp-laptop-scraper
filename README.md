# Amazon Automation Testing

This project is an automation testing suite for the Amazon website, designed to enhance the testing process for product searches. It utilizes Selenium WebDriver to interact with the web application, performing various actions such as navigating to the site, searching for products, and validating the results.

## Project Structure

```
amazon-automation-testing
├── src
│   ├── tests
│   │   └── test_amazon_search.py
│   ├── utils
│   │   └── browser_setup.py
│   └── config
│       └── settings.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd amazon-automation-testing
   ```

2. **Install dependencies:**
   It is recommended to use a virtual environment. You can create one using:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
   Then install the required packages:
   ```
   pip install -r requirements.txt
   ```

3. **Configure settings:**
   Modify the `src/config/settings.py` file if necessary to adjust any configuration settings.

## Running the Tests

To execute the automation tests, run the following command:
```
python -m unittest src/tests/test_amazon_search.py
```

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.