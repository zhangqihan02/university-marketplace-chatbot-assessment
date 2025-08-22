# pseudo code for automation testing
# Load the test cases from a test-cases.json
function load_test_cases(path):
    open the file at path
    parse the JSON into an array of test case objects
    return the array

# Generate a response from the chatbot.
function generate_response(user_input):
    send user_input to the chatbot using the system prompt
    receive the chatbot’s reply
    return the reply as a string

# Check whether all expected keywords/phrases are present in the response via string match
function check_expected_elements(response, expected_elements):
    convert response to lowercase for case‑insensitive matching
    for each element in expected_elements:
        if the element (lowercased) is not found in the response:
            return false
    return true ## this way, any missing elements will auto flag as false no matter how many elements are present

#main function to run tests
function run_tests():
    test_cases = load_test_cases("test-cases.json")
    results = empty list

    for each test_case in test_cases:
        response = generate_response(test_case.input)
        passed = check_expected_elements(response, test_case.expected_elements) ##boolean
        append {id: test_case.id, passed: passed, response: response} to results

    # Summarise outcomes
    count_passed = number of results where passed is true
    total = number of results
    print "Passed", count_passed, "/", total, "automated checks" ##stats

    # List failed cases for manual review
    for each result in results where passed is false:
        print "Test case", result.id, "failed"
        print "Response:", result.response

run_tests()