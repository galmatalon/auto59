# Auto59 - Playwright Test Automation Project

## Overview

**Auto59** is an end-to-end UI test automation project built using
**Playwright**.\
The project demonstrates a scalable and maintainable automation
framework designed for modern web applications.

It includes structured test architecture, reusable components, and HTML
reporting for test execution results.

------------------------------------------------------------------------

## Project Goals

The goal of this project is to demonstrate:

-   A professional automation project structure
-   End-to-end UI test coverage
-   Maintainable Page Object Model architecture
-   Scalable automation design
-   Clear reporting for test execution

------------------------------------------------------------------------

## Tech Stack

  Technology                Purpose
  ------------------------- ---------------------------
  Playwright                End-to-End Automation
  Node.js                   Runtime Environment
  JavaScript / TypeScript   Test Development
  Playwright Test Runner    Test Execution
  HTML Reports              Test Result Visualization

------------------------------------------------------------------------

## Project Structure

    auto59
    │
    ├── tests
    │   └── example.spec.ts
    │
    ├── pages
    │   ├── BasePage.ts
    │   └── HomePage.ts
    │
    ├── utils
    │   └── helpers.ts
    │
    ├── playwright.config.ts
    │
    └── package.json

### Key Components

**Tests** - Contains the automated test scenarios

**Pages** - Page Object Model implementation - Encapsulates UI
interactions

**Utils** - Shared helpers and utilities

**Configuration** - Playwright configuration for browsers, reporters,
and execution settings

------------------------------------------------------------------------

## Installation

Clone the repository:

``` bash
git clone https://github.com/galmatalon/auto59.git
```

Navigate to the project:

``` bash
cd auto59
```

Install dependencies:

``` bash
npm install
```

Install Playwright browsers:

``` bash
npx playwright install
```

------------------------------------------------------------------------

## Running Tests

Run all tests:

``` bash
npx playwright test
```

Run tests in headed mode:

``` bash
npx playwright test --headed
```

Run a specific test:

``` bash
npx playwright test example.spec.ts
```

------------------------------------------------------------------------

## Test Reports

Playwright generates a detailed HTML report that includes:

-   Test results
-   Execution steps
-   Screenshots
-   Error logs
-   Trace viewer

### Live Report

You can view the latest published report here:

https://galmatalon.github.io/auto59

------------------------------------------------------------------------

## Report Preview

Add a screenshot of the Playwright report here.

Example:

![Playwright Report](assets/playwright-report.png)

Create the following folder in the repository:

    assets/
       playwright-report.png

------------------------------------------------------------------------

## Test Execution Example

![Test Execution](assets/test-example.png)

------------------------------------------------------------------------

## Features

-   Cross-browser testing
-   Parallel execution
-   Page Object Model design
-   Automatic waiting for elements
-   Screenshot and trace capture
-   HTML reporting

------------------------------------------------------------------------

## Continuous Integration

This project can easily integrate with CI/CD platforms such as:

-   GitHub Actions
-   Jenkins
-   GitLab CI
-   Azure DevOps

------------------------------------------------------------------------

## Author

**Gal Matalon**

Automation Engineer\
Owner of Automation College

GitHub: https://github.com/galmatalon

------------------------------------------------------------------------

## License

This project is for educational and demonstration purposes.
