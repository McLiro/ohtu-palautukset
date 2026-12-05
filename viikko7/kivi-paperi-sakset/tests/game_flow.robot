*** Settings ***
Library    Browser
Library    Process
Suite Setup    Start Web App
Suite Teardown    Stop Web App
Test Setup    Open Game
Test Teardown    Close And Restart Web App

*** Variables ***
${BASE_URL}    http://127.0.0.1:5000
${WEB_PROCESS}    ${NONE}

*** Test Cases ***
Two Player Round Updates Score And Can Be Reset
    [Tags]    smoke    browser
    Select Options By    id=mode    value    pvp
    Click    button[type="submit"]
    Click    css=input[name="second_move"][value="s"]
    Click    css=button[name="first_move"][value="k"]

    ${game}=    Get Text    css=main
    Should Contain    ${game}    Kaksi pelaajaa
    Should Contain    ${game}    Ensimmäinen pelaaja: 1
    Should Contain    ${game}    Toinen pelaaja: 0
    Should Contain    ${game}    Tasapelit: 0
    Should Contain    ${game}    Ensimmäinen pelaaja: k
    Should Contain    ${game}    Toinen pelaaja: s

    Click    text=Uusi peli
    ${menu}=    Get Text    css=main
    Should Contain    ${menu}    Pelimuoto
    Should Not Contain    ${menu}    Pelitilanne

AI Round Shows The Computer Move
    [Tags]    smoke    browser
    Select Options By    id=mode    value    ai
    Click    button[type="submit"]

    ${second_player_choices}=    Get Element Count    css=input[name="second_move"]
    Should Be Equal As Integers    ${second_player_choices}    0
    Click    css=button[name="first_move"][value="k"]

    ${game}=    Get Text    css=main
    Should Contain    ${game}    Tekoaly
    Should Contain    ${game}    Viimeisin kierros
    Should Contain    ${game}    Ensimmäinen pelaaja: k
    Should Match Regexp    ${game}    (?s).*Toinen pelaaja: [kps].*

Game Ends When The First Player Wins Three Rounds With A Two-Point Lead
    [Tags]    browser
    Select Options By    id=mode    value    pvp
    Click    button[type="submit"]

    Click    css=input[name="second_move"][value="s"]
    Click    css=button[name="first_move"][value="k"]
    Click    css=input[name="second_move"][value="s"]
    Click    css=button[name="first_move"][value="k"]

    ${game}=    Get Text    css=main
    Should Contain    ${game}    Ensimmäinen pelaaja: 2
    Should Not Contain    ${game}    Peli päättyi.
    ${moves}=    Get Element Count    css=button[name="first_move"]
    Should Be Equal As Integers    ${moves}    3

    Click    css=input[name="second_move"][value="k"]
    Click    css=button[name="first_move"][value="s"]
    Click    css=input[name="second_move"][value="s"]
    Click    css=button[name="first_move"][value="k"]

    ${game}=    Get Text    css=main
    Should Contain    ${game}    Ensimmäinen pelaaja: 3
    Should Contain    ${game}    Toinen pelaaja: 1
    Should Contain    ${game}    Peli päättyi. Ensimmäinen pelaaja voitti!
    ${moves}=    Get Element Count    css=button[name="first_move"]
    Should Be Equal As Integers    ${moves}    0

Game Does Not End At Three Wins Without A Two-Point Lead
    [Tags]    browser
    Select Options By    id=mode    value    pvp
    Click    button[type="submit"]

    FOR    ${index}    IN RANGE    2
        Click    css=input[name="second_move"][value="s"]
        Click    css=button[name="first_move"][value="k"]
    END
    Click    css=input[name="second_move"][value="k"]
    Click    css=button[name="first_move"][value="s"]
    Click    css=input[name="second_move"][value="k"]
    Click    css=button[name="first_move"][value="s"]
    Click    css=input[name="second_move"][value="s"]
    Click    css=button[name="first_move"][value="k"]

    ${game}=    Get Text    css=main
    Should Contain    ${game}    Ensimmäinen pelaaja: 3
    Should Contain    ${game}    Toinen pelaaja: 2
    Should Not Contain    ${game}    Peli päättyi.
    ${moves}=    Get Element Count    css=button[name="first_move"]
    Should Be Equal As Integers    ${moves}    3

    Click    css=input[name="second_move"][value="s"]
    Click    css=button[name="first_move"][value="k"]

    ${game}=    Get Text    css=main
    Should Contain    ${game}    Ensimmäinen pelaaja: 4
    Should Contain    ${game}    Toinen pelaaja: 2
    Should Contain    ${game}    Peli päättyi. Ensimmäinen pelaaja voitti!
    ${moves}=    Get Element Count    css=button[name="first_move"]
    Should Be Equal As Integers    ${moves}    0

Game Ends When The Second Player Wins Three Rounds With A Two-Point Lead
    [Tags]    browser
    Select Options By    id=mode    value    pvp
    Click    button[type="submit"]

    FOR    ${index}    IN RANGE    2
        Click    css=input[name="second_move"][value="k"]
        Click    css=button[name="first_move"][value="s"]
    END
    Click    css=input[name="second_move"][value="s"]
    Click    css=button[name="first_move"][value="k"]
    Click    css=input[name="second_move"][value="k"]
    Click    css=button[name="first_move"][value="s"]

    ${game}=    Get Text    css=main
    Should Contain    ${game}    Ensimmäinen pelaaja: 1
    Should Contain    ${game}    Toinen pelaaja: 3
    Should Contain    ${game}    Peli päättyi. Toinen pelaaja voitti!
    ${moves}=    Get Element Count    css=button[name="first_move"]
    Should Be Equal As Integers    ${moves}    0

*** Keywords ***
Start Web App
    ${python}=    Evaluate    sys.executable    modules=sys
    ${process}=    Start Process    ${python}    src/web.py    cwd=${CURDIR}${/}..    stdout=${OUTPUT DIR}${/}web-server.log
    Set Suite Variable    ${WEB_PROCESS}    ${process}
    Wait Until Keyword Succeeds    30 sec    500 ms    Web App Is Ready    ${python}

Web App Is Ready
    [Arguments]    ${python}
    ${result}=    Run Process    ${python}    -c    import urllib.request as r;r.urlopen('http://127.0.0.1:5000/').read()
    Should Be Equal As Integers    ${result.rc}    0

Stop Web App
    Terminate Process    ${WEB_PROCESS}
    Wait For Process    ${WEB_PROCESS}

Close And Restart Web App
    Close Browser
    Stop Web App
    Start Web App

Open Game
    Set Browser Timeout    30 seconds
    New Browser    chromium
    New Page    about:blank
    Wait Until Keyword Succeeds    30 sec    500 ms    Go To    ${BASE_URL}
