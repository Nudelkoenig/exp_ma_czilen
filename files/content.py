
welcome_text = """
<b>Liebe Teilnehmer\*innen,</b><br><br>
vielen Dank für Ihre Bereitschaft, an dieser Studie zur Auswahl von Führungspersonen teilzunehmen!<br>
Sie findet im Rahmen meiner Masterarbeit im Studiengang Psychologie an der Uni Göttingen statt.<br>

Die Bearbeitung der Studie wird ca. 15 - 20 Minuten dauern. Dabei werde ich Sie bitten, sich ein Szenario vorzustellen 
und sich in eine Rolle hineinzuversetzen.<br><b>Bitte versuchen Sie, sich so gut wie möglich in diese Rolle hineinzudenken.</b><br>

Informationen zur konkreten Fragestellung der Untersuchung erhalten Sie nach der Bearbeitung der Studie.<br>

Bei weiteren Fragen kontaktieren Sie mich gerne.<br>
Versuchsleitung: anna-lena.cziborra@psych.uni-goettingen.de<br><br>

<b>Vergütung:</b><br>
Teilnehmer\*innen haben die Möglichkeit an der Geldverlosung in Form einer Banküberweisung teilzunehmen:<br>
1 x 150 Euro<br>
1 x 100 Euro<br>
1 x 50 Euro<br>
20 x 10 Euro<br>

Psychologie-Student\*innen der Uni Göttingen können 0,5 Versuchspersonenstunden erwerben.<br>

Nutzer\*innen von Survey-Circle erhalten nach der Studie einen Survey-Code.<br><br>

Die Teilnahme an diesem Experiment ist freiwillig. Es steht Ihnen frei, das Experiment jederzeit ohne Nennung von Gründen
abzubrechen. Schließen Sie hierzu einfach das Browserfenster. Nur vollständig ausgefüllte Experimente werden ausgewertet.<br><br>

Auf den nächsten Seiten erhalten Sie Informationen zum Datenschutz und können daraufhin die Studie starten.
<br><br>

"""

screening_page_content = dict(
    title="Teilnahmeregistrierung",
    button_text="Registrieren",
    screening_info=(
        "Bevor Sie an dieser Studie teilnehmen können, müssen wir sicher gehen, dass "
        "Sie nicht bereits an dieser oder einer ähnlichen Studie teilgenommen haben. "
        "Dazu möchten wir Sie bitten, Ihre E-Mailadresse einzutragen. Dies dient "
        "gleichzeitig der Dokumentation Ihrer Teilnahme."
    ),
    email_instruction="Ihre E-Mailadresse:",
    email_pattern=r"[^@]+@[^@]+\.[^@]+",
    email_match_hint="Bitte geben Sie eine gültige E-Mailadresse ein",
    data_protection_info=(
        "Ihre hier eingegebene E-Mail-Adresse wird getrennt von Ihrem "
        "Experimentaldatensatz und in einer kodierten Form, die keine Nutzung für "
        "andere Zwecke als den Abgleich mit E-Mailadressen von anderen Teilnehmenden "
        "ermöglicht, gespeichert."
    ),
    exclusion_title="Teilnahme nicht möglich",
    exclusion_icon="times-circle",
    exclusion_message="Leider können Sie an diesem Experiment nicht teilnehmen, da Sie"
                      "bereits and dieser oder einer sehr ähnlichen Studie teilgenommen"
                      "haben.<br><br>"
                      "Bei Fragen können Sie sich gerne an folgende E-Mail-Adresse wenden: "
                      "anna-lena.cziborra@psych.uni-goettingen.de",
)

informed_consent_content = dict(
    title="Informationen für Teilnehmende",
    experimenter_in_charge="Johannes Rollwage",
    experimenter_in_charge_email="rollwage@psych.uni-goettingen.de",
    study_email="anna-lena.cziborra@psych.uni-goettingen.de",
    consent_accept_label="Einwilligen",
    consent_reject_label="Ablehnen",

    # language=HTML
    introduction="""Liebe Teilnehmende, wir bitten Sie um Ihre Einwilligung in die 
    Erhebung und Verarbeitung der im Rahmen dieser Studie erhobenen Daten.
    """,

    # language=HTML
    study_info="""<span style="font-size: 1.4em; "><b>Informationen zur Studie</b>
    </span>
    <br>
    In dieser Studie werden Sie gebeten, sich ein Szenario vorzustellen und sich in eine dazu gehörige Rolle 
    hineinzuversetzen. Anschließend werden Sie eine Entscheidung treffen und wir werden Sie um die Beantwortung einiger 
    Fragen bitten.
    Die Bearbeitungsdauer beträgt 20 Minuten. Durch Ihre Teilnahme
    können Sie an einer Gewinnverlosung teilnehmen. Sie können Geldbeträge in
    einer Höhe von 10 €, 50 €, 100 €, oder 150€ gewinnen. Psychologiestudierende können sich
    für ihre Teilnahme zusätzlich eine halbe Versuchspersonenstunde bescheinigen lassen.
    <br><br>
    <b>Ihre Teilnahme ist selbstverständlich freiwillig.</b> Es steht Ihnen frei, die 
    Teilnahme jederzeit ohne Angabe von Gründen abzubrechen. Bei Fragen zur Studie oder 
    den Teilnahmeinformationen wenden sie sich bitte an <span style="color: blue; ">
    {study_email}</span>. Verantwortlich für diese Studie ist {experimenter_in_charge} 
    ({experimenter_in_charge_email}).
    """,

    # language=HTML
    data_processing_info=""" <span style="font-size: 1.4em; "><b>Informationen zur 
    Datenverarbeitung</b></span> 
    <br>
    Je nachdem, für welche Vergütungsoption Sie sich entscheiden, bitten wir Sie um Ihre 
    Einwilligung in die Erhebung und Verarbeitung der dazu erforderlichen Daten. Über 
    den Modus Ihrer Auszahlung können Sie am Ende der Studie entscheiden:
    <br>
    <ul>
        <li>Für die Teilnahme an der Verlosung benötigen wir Ihre E-Mailadresse und im
            Gewinnfall zu einem späteren Zeitpunkt zusätzliche Angaben, damit wir Ihnen
            den Gewinn überweisen lassen können</li>
        <li>Für die Bescheinigung von Versuchspersonenstunden benötigen wir zusätzlich
            zur E-Mailadresse Ihren vollständigen Namen und Ihre Matrikelnummer</li>
        <li>Wenn Sie nicht an der Verlosung teilnehmen möchten, benötigen wir keine 
            Angaben von Ihnen</li>
    </ul>
    <b>Die personenbezogenen Daten werden getrennt von Ihren übrigen Eingaben im Rahmen 
    dieser Studie gespeichert und können nicht mit ihnen zusammengeführt werden.</b> Sie 
    werden ausschließlich für die Teilnahme an der Gewinnverlosung und für die 
    Bescheinigung von Versuchspersonenstunden erhoben. Über den untenstehenden Link 
    (öffnet in neuem Tab) können Sie ein Hinweisblatt nach Art. 13 DSGVO mit weiteren 
    Informationen ansehen und abspeichern.

    Bitte tragen Sie keine persönlichen Daten oder Daten, die Sie persönlich 
    identifizieren könnten in die Freitextfelder dieser Studie ein.
    """,

    info_sheet_link_text="Hinweisblatt nach Art. 13 DSGVO",

    # language=HTML
    consent=
    """<span style="font-size: 1.4em; "><b>Einwilligungserklärung</b></span>
    <br>
    Ich habe keine weiteren Fragen und willige hiermit als Teilnehmende:r in die 
    beschriebene Datenerhebung und -verarbeitung ein.
    """,

    consent_reject_title="Ablehnung der Teilnahme",
    consent_reject_icon="times-circle",

    # language=HTML
    consent_reject_message=
    """Sie haben nicht in die Teilnahme eingewilligt und damit die Studie abgebrochen.
    Sie können diese Seite nun schließen.
    <br><br>
    <b>Es werden keinerlei personenbezogene Informationen über Sie gespeichert.</b>
    <br><br>
    Falls Sie Fragen haben, melde Sie sich gerne unter <span style="color: blue; ">
    {study_email}</span>
    """
)

# TODO: modify instruction
flow_info_old = """
<br>
In dieser Studie geht es um die Auswahl von Führungspersonen.<br><br>
Im Folgenden werden Sie gebeten, sich in die Rolle einer*eines Angestellten in einem größeren, fiktiven Unternehmen hineinzuversetzen. 
Diese*r Angestellte hat die Möglichkeit zu wählen, für welche Führungsperson sie*er in Zukunft arbeiten wird.
<br><br>
Hierzu erhalten Sie Informationen über die wirtschaftliche und soziale Situation des fiktiven Unternehmens. 
Daraufhin werden Ihnen die Profile von zwei Führungspersonen präsentiert. Im Anschluss dürfen Sie sich, in der Rolle der*des Angestellten, 
zwischen den beiden Führungspersonen entscheiden und werden gebeten, ein paar Fragen zu diesen zu beantworten.
<br><br>
Jetzt geht es los! Bitte sorgen Sie für möglichst wenig Ablenkung, während Sie an der Studie arbeiten!
<br><br>
Bitte klicken Sie auf „Weiter“, um die Studie zu starten<br><br>

"""

flow_info_new = """
<br>
In dieser Studie geht es um die Auswahl von Führungspersonen.<br><br>

Im Folgenden werden Sie gebeten, sich in die Rolle einer\*eines Angestellten in einem größeren, fiktiven Unternehmen hineinzuversetzen. 
Diese\*r Angestellte hat die Möglichkeit zu wählen, für welche Führungsperson sie\*er in Zukunft arbeiten wird.
<br><br>
Hierzu werden Ihnen die Profile von zwei Führungspersonen präsentiert. Daraufhin erhalten Sie Informationen über die wirtschaftliche 
und soziale Situation des Unternehmens. Im Anschluss dürfen Sie sich, in der Rolle der\*des Angestellten, 
zwischen den beiden Führungspersonen entscheiden und werden gebeten, ein paar Fragen zu den diesen zu beantworten.
<br><br>
Jetzt geht es los! Bitte sorgen Sie für möglichst wenig Ablenkung, während Sie an der Studie arbeiten!
<br><br>
Bitte klicken Sie auf „Weiter“, um die Studie zu starten

"""

corp_sit_high_old = """
<br>
<b>Bitte versuchen Sie, sich in folgende Situation hineinzuversetzen:</b><br><br>

Sie arbeiten in einem größeren Unternehmen. Dieses ist durch zahlreiche Fehlinvestitionen tief in die roten Zahlen gerutscht. 
Auch das Betriebsklima ist schon seit langer Zeit schlecht. Zwischen einigen Mitarbeiter\*innen gibt es schwelende Konflikte, 
viele sind unzufrieden, der Krankenstand ist hoch und einige fähige und kompetente Kolleg\*innen haben das Unternehmen bereits verlassen.<br><br>

Es ist eine Restrukturierung geplant, welche die Zufriedenheit der Mitarbeiter\*innen und damit das Betriebsklima verbessern 
sowie die drohende Insolvenz des Unternehmens abwenden soll. Im Zuge dieser Restrukturierungsmaßnahme wird Ihre bisherige 
Arbeitsstelle gestrichen und die Mitarbeiter\*innen Ihrer Abteilung werden zwei anderen Abteilungen des Unternehmens zugeteilt. 
Die Aufgaben und Rahmenbedingungen unterscheiden sich dabei zwischen diesen beiden Abteilungen nicht. 
Es gibt jedoch unterschiedliche Abteilungsleiter\*innen.<br><br>

Nach Ablauf eines Jahres soll geprüft werden, wie erfolgreich die jeweiligen Abteilungen sind. Hierzu sollen die Verkaufszahlen des Teams, 
die Effektivität der Arbeitsabläufe sowie die Zufriedenheit und Motivation der Mitarbeiter\*innen erhoben werden. 
Der weniger erfolgreichen Abteilung drohen Rationalisierungsmaßnahmen und eventuell sogar die vollständige Auflösung. <br><br>

Um den Erfolg der Restrukturierung zu maximieren, möchte die Unternehmensleitung gern Ihre Wünsche und Vorstellungen berücksichtigen.
Sie werden gebeten, anzugeben, in welcher der beiden Abteilungen Sie zukünftig mitarbeiten möchten. Um Ihnen die Entscheidung 
zu erleichtern, werden Ihnen die Abteilungsleiter\*innen im Folgenden mit einem kurzen Text vorgestellt.<br><br>

<br><br>
"""

corp_sit_low_old = """
<br>
<b>Bitte versuchen Sie, sich in folgende Situation hineinzuversetzen:</b><br><br>

Sie arbeiten in einem größeren Unternehmen. Dieses ist schon seit langem marktführend in der Branche. 
Die Ertrags- und Auftragslage sind hervorragend. Auch das Betriebsklima ist ausgezeichnet. Die Mitarbeiter\*innen sind zufrieden, 
es gibt kaum Konflikte zwischen ihnen, der Krankenstand ist niedrig und die Fluktuation gering.<br><br>

Um die marktführende Position des Unternehmens zu festigen und auch zukünftig die Wettbewerbsfähgkeit sicherzustellen, 
sollen zwei neue Abteilungen gegründet werden. In diesem Zuge wird Ihre bisherige Arbeitsstelle in eine der beiden neuen 
Abteilungen verlegt. Die Aufgaben und Rahmenbedingungen in den Abteilungen unterscheiden sich nicht. 
Es gibt jedoch unterschiedliche Abteilungsleiter*innen.<br><br>

Nach Ablauf eines Jahres soll geprüft werden, wie erfolgreich die jeweiligen Abteilungen sind. 
Hierzu sollen die Verkaufszahlen des Teams, die Effektivität der Arbeitsabläufe sowie 
die Zufriedenheit und Motivation der Mitarbeiter*innen erhoben werden. Dies geschieht routinemäßig als Qualitätssichernde Maßnahme.<br><br>

Um den Erfolg der neuen Abteilungen zu maximieren, möchte die Unternehmensleitung gern Ihre Wünsche und Vorstellungen berücksichtigen.
Sie werden gebeten, anzugeben, in welcher der beiden Abteilungen Sie zukünftig mitarbeiten möchten. 
Um Ihnen die Entscheidung zu erleichtern, werden Ihnen die Abteilungsleiter*innen im Folgenden mit einem kurzen Text vorgestellt.<br><br>

"""
back_info_high = """
<br>
<b>Bitte versuchen Sie, sich in folgende Situation hineinzuversetzen:</b><br><br>

Sie arbeiten in einem größeren Unternehmen. Die Abteilung, in der Sie arbeiten, soll aufgelöst werden. Ihre bisherige Arbeitsstelle 
wird in diesem Zuge gestrichen und die Mitarbeiter\*innen Ihrer Abteilung werden auf zwei andere Abteilungen des Unternehmens verteilt. 
Die Aufgaben und Rahmenbedingungen in den Abteilungen unterscheiden sich nicht. Es gibt jedoch unterschiedliche Abteilungsleiter\*innen.<br><br>

Um den Erfolg der Restrukturierung zu sichern, möchte die Unternehmensleitung gern Ihre Wünsche und Vorstellungen berücksichtigen.
Sie werden gebeten, anzugeben, in welcher der beiden Abteilungen Sie zukünftig mitarbeiten möchten. Um Ihnen die Entscheidung zu erleichtern, 
werden Ihnen die Abteilungsleiter\*innen im Folgenden mit einem kurzen Text vorgestellt.<br><br>

<br><br>
"""

back_info_low = """
<br>
<b>Bitte versuchen Sie, sich in folgende Situation hineinzuversetzen:</b><br><br>

Sie arbeiten in einem größeren Unternehmen. Ihre bisherige Arbeitsstelle wird in eine von zwei neuen Abteilungen verlegt werden. 
Die Aufgaben und Rahmenbedingungen unterscheiden sich nicht. Es gibt jedoch unterschiedliche Abteilungsleiter\*innen.<br><br>

Um den Erfolg der neuen Abteilung zu maximieren, möchte die Unternehmensleitung gern Ihre Wünsche und Vorstellungen berücksichtigen.
Sie werden gebeten, anzugeben, in welcher der beiden Abteilungen Sie zukünftig mitarbeiten möchten. Um Ihnen die Entscheidung zu erleichtern,
werden Ihnen die Abteilungsleiter\*innen im Folgenden mit einem kurzen Text vorgestellt.<br><br>

<br><br>
"""
name_mueller = """" 
<strong><p style="text-align: center; font-size:26px; bold">B. Müller</p></strong><br>
"""

name_schmitt = """
<strong><p style="text-align: center; font-size:26px; bold">A. Schmitt</p></strong><br>
"""
profile_consi_mueller = """
<br>

<b>Frage 1:</b> Bitte machen Sie einige kurze Angaben zu Ihrer Person und Ihrem Werdegang!<br><br>
<b>Antwort 1:</b> Ich lebe in Kassel, bin 44 Jahre alt, und habe eine Familie mit 2 Kindern. Nach meinem Abitur 
habe ich 5 Jahre an der Universität in Göttingen Betriebswirtschaft studiert und den Abschluss als 
Master of Business Administration erworben. Ich habe dann bei einer Consulting-Firma gearbeitet 
und war dort an verschiedenen Projekten beteiligt, die ich später auch hauptverantwortlich leitete. 
Inzwischen bin ich seit 11 Jahren im hiesigen Unternehmen tätig und leite diese Abteilung seit 4 Jahren.<br><br>

<b>Frage 2:</b> Welche Prioritäten setzen Sie bei der Gruppenarbeit?<br><br>
<b>Antwort 2:</b> Ich handle generell nach dem Motto: "Das Team ist mein größtes Kapital. Mit ihm steht und fällt der Erfolg".
Meine Teammitglieder sollen sich wohlfühlen und erfolgreich arbeiten. Gegenüber meinen Mitarbeiter\*innen 
betone ich stets, dass es wichtig ist, mit seiner Tätigkeit zufrieden zu sein. Wenn ich sehe, 
dass jemand gute Arbeit geleistet hat, lobe ich den- oder diejenigen natürlich, um ihn oder sie zu motivieren. 
Konfrontationen versuche ich zu vermeiden, damit die Stimmung im Team nicht umschlägt.<br><br>

<b>Frage 3:</b> Wie gestalten Sie das Verhältnis zu Ihren Teammitgliedern und die Rollenverteilung in Ihrer Abteilung?<br><br>
<b>Antwort 3:</b> Ich bin gern nah an meinem Team dran. Meine Mitarbeiter\*innen brauchen nicht zu zögern und können 
mit Ideen oder Problemen jeder Art direkt zu mir kommen. Ich höre ihnen aufmerksam zu. Was die Rollenverteilung 
angeht, werde ich erst dann aktiv, wenn diese sich nicht während der Arbeit von selbst ergibt.<br><br>

<b>Frage 4:</b> Wie treffen Sie wichtige Entscheidungen in Ihrer Abteilung?<br><br>
<b>Antwort 4:</b> Wenn Entscheidungen anstehen, hole ich alle Teammitglieder ins Boot und lasse sie mitwirken. 
Mich interessiert, was sie zu den Angelegenheiten zu sagen haben und wie sie entscheiden würden, da sie 
schließlich auch mit den Konsequenzen der Entscheidungen leben müssen. Manchmal könnte ich aber Taten schneller
umsetzen, wenn ich nicht immer jede einzelne Person informieren und die Möglichkeit zur Diskussion bieten würde.<br><br>

<b>Frage 5:</b> Wie strukturieren Sie Arbeitsabläufe und die Kommunikation in Ihrem Team?<br><br>
<b>Antwort 5:</b> Generell lasse ich mein Team möglichst eigenständig arbeiten sowie kommunizieren und leite Aufgaben 
bewusst wenig an. Ich bin der Meinung, das zahlt sich aus, da die Abteilung so am erfolgreichsten ist. 
Natürlich interessieren mich auch die zu erledigenden Aufgaben, aber ich kümmere mich generell eher um 
die Rahmenbedingungen, damit mein Team optimal ausgestattet ist und seine Aufgaben aus eigener Kraft schafft.<br><br>

"""

profile_consi_schmitt = """
<br>

<b>Frage 1:</b> Bitte machen Sie einige kurze Angaben zu Ihrer Person und Ihrem Werdegang!<br><br>
<b>Antwort 1:</b> Ich lebe in Kassel, bin 44 Jahre alt, und habe eine Familie mit 2 Kindern. Nach meinem Abitur 
habe ich 5 Jahre an der Universität in Göttingen Betriebswirtschaft studiert und den Abschluss als 
Master of Business Administration erworben. Ich habe dann bei einer Consulting-Firma gearbeitet 
und war dort an verschiedenen Projekten beteiligt, die ich später auch hauptverantwortlich leitete. 
Inzwischen bin ich seit 11 Jahren im hiesigen Unternehmen tätig und leite diese Abteilung seit 4 Jahren.<br><br>

<b>Frage 2:</b> Welche Prioritäten setzen Sie bei der Gruppenarbeit?<br><br>
<b>Antwort 2:</b> Ich handle generell nach dem Motto: "Das Team ist mein größtes Kapital. Mit ihm steht und fällt der Erfolg".
Meine Teammitglieder sollen sich wohlfühlen und erfolgreich arbeiten. Gegenüber meinen Mitarbeiter\*innen 
betone ich stets, dass es wichtig ist, mit seiner Tätigkeit zufrieden zu sein. Wenn ich sehe, 
dass jemand gute Arbeit geleistet hat, lobe ich den- oder diejenigen natürlich, um ihn oder sie zu motivieren. 
Konfrontationen versuche ich zu vermeiden, damit die Stimmung im Team nicht umschlägt.<br><br>

<b>Frage 3:</b> Wie gestalten Sie das Verhältnis zu Ihren Teammitgliedern und die Rollenverteilung in Ihrer Abteilung?<br><br>
<b>Antwort 3:</b> Ich bin gern nah an meinem Team dran. Meine Mitarbeiter\*innen brauchen nicht zu zögern und können 
mit Ideen oder Problemen jeder Art direkt zu mir kommen. Ich höre ihnen aufmerksam zu. Was die Rollenverteilung 
angeht, werde ich erst dann aktiv, wenn diese sich nicht während der Arbeit von selbst ergibt.<br><br>

<b>Frage 4:</b> Wie treffen Sie wichtige Entscheidungen in Ihrer Abteilung?<br><br>
<b>Antwort 4:</b> Wenn Entscheidungen anstehen, hole ich alle Teammitglieder ins Boot und lasse sie mitwirken. 
Mich interessiert, was sie zu den Angelegenheiten zu sagen haben und wie sie entscheiden würden, da sie 
schließlich auch mit den Konsequenzen der Entscheidungen leben müssen. Manchmal könnte ich aber Taten schneller
umsetzen, wenn ich nicht immer jede einzelne Person informieren und die Möglichkeit zur Diskussion bieten würde.<br><br>

<b>Frage 5:</b> Wie strukturieren Sie Arbeitsabläufe und die Kommunikation in Ihrem Team?<br><br>
<b>Antwort 5:</b> Generell lasse ich mein Team möglichst eigenständig arbeiten sowie kommunizieren und leite Aufgaben 
bewusst wenig an. Ich bin der Meinung, das zahlt sich aus, da die Abteilung so am erfolgreichsten ist. 
Natürlich interessieren mich auch die zu erledigenden Aufgaben, aber ich kümmere mich generell eher um 
die Rahmenbedingungen, damit mein Team optimal ausgestattet ist und seine Aufgaben aus eigener Kraft schafft.<br><br>

"""

profile_ini_mueller = """
<br>

<b>Frage 1:</b> Bitte machen Sie einige kurze Angaben zu Ihrer Person und Ihrem Werdegang!<br><br>
<b>Antwort 1:</b> Ich bin 42 Jahre alt und lebe mit meiner Familie in Göttingen. Ich habe nach dem Schulabschluss 
zunächst eine kaufmännische Ausbildung in einer mittelständischen Firma in Kassel absolviert, bei welcher 
ich dann auch 12 Jahre beschäftigt war, die letzten 6 Jahre leitete ich eine 10-köpfige Abteilung. 
Während dieser Zeit habe ich außerdem ein berufsbegleitendes Betriebswirtschaftsstudium abgeschlossen. 
Im hiesigen Unternehmen bin ich nunmehr seit 8 Jahren beschäftigt und leite diese Abteilung seit 3 Jahren.<br><br>

<b>Frage 2:</b> Welche Prioritäten setzen Sie bei der Gruppenarbeit?<br><br>
<b>Antwort 2:</b> Ich orientiere mich vor allem am Ziel der Abteilung. Über allem steht für mich das rechtzeitige 
Erfüllen der Aufgaben und dabei hohe Qualität zu garantieren. Mir ist wichtig, dass meine Teammitglieder
ihre Arbeit gern machen, aber die Bewältigung der Aufgaben steht für mich im Vordergrund. So herrscht in
meinem Team ohne weiteres Zutun eine zielbewusste Atmosphäre. Arbeitszufriedenheit ist mir wichtig, doch ich 
lege nicht den Fokus darauf. Wenn Fehler auftreten, thematisiere ich diese, damit sie nicht noch einmal vorkommen.<br><br>

<b>Frage 3:</b> Wie gestalten Sie das Verhältnis zu Ihren Teammitgliedern und die Rollenverteilung in Ihrer Abteilung?<br><br>
<b>Antwort 3:</b> Ich nehme meine Leitungsposition in der Abteilung ernst, schaffe es dadurch jedoch nicht immer, für alles 
sofort zur Stelle zu sein. Bei der Arbeit sind meine Teammitglieder in erster Linie Kollege\*innen für mich. Ich spiele 
mich nicht als Chef\*in auf, aber meinem Team ist klar, dass ich die Zügel in der Hand habe. Ich vermeide Missverständnisse 
über meine Position, damit meine Abteilung die Ziele gut erreicht.<br><br>

<b>Frage 4:</b> Wie treffen Sie wichtige Entscheidungen in Ihrer Abteilung?<br><br>
<b>Antwort 4:</b> Sind Entscheidungen zu treffen, höre ich mir an, was die anderen zu sagen haben und bedenke das. Dennoch bin 
ich am Ende die Person, die die Entscheidung trifft. Ich kann mir nicht jedes Mal die Zeit nehmen, meine Entscheidungen 
ausführlich zu erklären. Bevor ich handle, beziehe ich nicht immer mein Team ein und das ist meiner Meinung nach auch 
nicht immer leistbar.<br><br>

<b>Frage 5:</b> Wie strukturieren Sie die Arbeitsabläufe und die Kommunikation in Ihrem Team?<br><br>
<b>Antwort 5:</b> In meiner Abteilung ist es klar geregelt, wie sich alle untereinander erreichen können und auf dem Laufenden 
halten. Ich plane die Arbeitsabläufe im Detail und stelle einen genauen Plan dafür auf, welche Aufgaben wie erledigt 
werden sollen, sodass alle zu jeder Zeit gut informiert sind. Auf diese Weise mache ich es den Teammitgliedern einfach, 
sich nach den geplanten Arbeitsabläufen und Strategien zu richten.<br><br>

"""

profile_ini_schmitt = """
<br>

<b>Frage 1:</b> Bitte machen Sie einige kurze Angaben zu Ihrer Person und Ihrem Werdegang!<br><br>
<b>Antwort 1:</b> Ich bin 42 Jahre alt und lebe mit meiner Familie in Göttingen. Ich habe nach dem Schulabschluss 
zunächst eine kaufmännische Ausbildung in einer mittelständischen Firma in Kassel absolviert, bei welcher 
ich dann auch 12 Jahre beschäftigt war, die letzten 6 Jahre leitete ich eine 10-köpfige Abteilung. 
Während dieser Zeit habe ich außerdem ein berufsbegleitendes Betriebswirtschaftsstudium abgeschlossen. 
Im hiesigen Unternehmen bin ich nunmehr seit 8 Jahren beschäftigt und leite diese Abteilung seit 3 Jahren.<br><br>

<b>Frage 2:</b> Welche Prioritäten setzen Sie bei der Gruppenarbeit?<br><br>
<b>Antwort 2:</b> Ich orientiere mich vor allem am Ziel der Abteilung. Über allem steht für mich das rechtzeitige 
Erfüllen der Aufgaben und dabei hohe Qualität zu garantieren. Mir ist wichtig, dass meine Teammitglieder
ihre Arbeit gern machen, aber die Bewältigung der Aufgaben steht für mich im Vordergrund. So herrscht in
meinem Team ohne weiteres Zutun eine zielbewusste Atmosphäre. Arbeitszufriedenheit ist mir wichtig, doch ich 
lege nicht den Fokus darauf. Wenn Fehler auftreten, thematisiere ich diese, damit sie nicht noch einmal vorkommen.<br><br>

<b>Frage 3:</b> Wie gestalten Sie das Verhältnis zu Ihren Teammitgliedern und die Rollenverteilung in Ihrer Abteilung?<br><br>
<b>Antwort 3:</b> Ich nehme meine Leitungsposition in der Abteilung ernst, schaffe es dadurch jedoch nicht immer, für alles 
sofort zur Stelle zu sein. Bei der Arbeit sind meine Teammitglieder in erster Linie Kollege\*innen für mich. Ich spiele 
mich nicht als Chef\*in auf, aber meinem Team ist klar, dass ich die Zügel in der Hand habe. Ich vermeide Missverständnisse 
über meine Position, damit meine Abteilung die Ziele gut erreicht.<br><br>

<b>Frage 4:</b> Wie treffen Sie wichtige Entscheidungen in Ihrer Abteilung?<br><br>
<b>Antwort 4:</b> Sind Entscheidungen zu treffen, höre ich mir an, was die anderen zu sagen haben und bedenke das. Dennoch bin 
ich am Ende die Person, die die Entscheidung trifft. Ich kann mir nicht jedes Mal die Zeit nehmen, meine Entscheidungen 
ausführlich zu erklären. Bevor ich handle, beziehe ich nicht immer mein Team ein und das ist meiner Meinung nach auch 
nicht immer leistbar.<br><br>

<b>Frage 5:</b> Wie strukturieren Sie die Arbeitsabläufe und die Kommunikation in Ihrem Team?<br><br>
<b>Antwort 5:</b> In meiner Abteilung ist es klar geregelt, wie sich alle untereinander erreichen können und auf dem Laufenden 
halten. Ich plane die Arbeitsabläufe im Detail und stelle einen genauen Plan dafür auf, welche Aufgaben wie erledigt 
werden sollen, sodass alle zu jeder Zeit gut informiert sind. Auf diese Weise mache ich es den Teammitgliedern einfach, 
sich nach den geplanten Arbeitsabläufen und Strategien zu richten.<br><br>

"""

corp_sit_high_new = """
<br>
<b>Bitte versuchen Sie, sich in folgende Situation hineinzuversetzen:</b><br><br>

Bevor Sie sich für eine der beiden Führungspersonen entscheiden, bedenken Sie die aktuelle Lage des Unternehmens:<br><br>

Das Unternehmen, in welchem Sie beschäftigt sind, ist durch zahlreiche Fehlinvestitionen tief in die roten Zahlen gerutscht. 
Auch das Betriebsklima ist schon seit langer Zeit schlecht. Zwischen einigen Mitarbeiter\*innen gibt es schwelende Konflikte, 
viele sind unzufrieden, der Krankenstand ist hoch und einige fähige und kompetente Kolleg\*innen haben das Unternehmen 
bereits verlassen.<br><br>
Nach Ablauf eines Jahres soll geprüft werden, wie erfolgreich die neuen Abteilungen, zwischen denen Sie sich heute entscheiden dürfen,
jeweils sind. Hierzu sollen die Verkaufszahlen des Teams, die Effektivität der Arbeitsabläufe sowie die Zufriedenheit 
und Motivation der Mitarbeiter\*innen erhoben werden. Der weniger erfolgreichen Abteilung drohen Rationalisierungsmaßnahmen 
und eventuell sogar die vollständige Auflösung.<br><br>

"""

corp_sit_low_new = """
<br>
<b>Bitte versuchen Sie, sich in folgende Situation hineinzuversetzen:</b><br><br>

Bevor Sie sich für eine der beiden Führungspersonen entscheiden, bedenken Sie die aktuelle Lage des Unternehmens:<br><br>

Das Unternehmen, in welchem Sie beschäftigt sind, ist schon seit langem marktführend in der Branche. 
Die Ertrags- und Auftragslage sind hervorragend. Auch das Betriebsklima ist ausgezeichnet. Die Mitarbeiter*innen sind 
zufrieden, es gibt kaum Konflikte zwischen ihnen, der Krankenstand ist niedrig und die Fluktuation gering.<br><br>

Nach Ablauf eines Jahres soll geprüft werden, wie erfolgreich die neuen Abteilungen, zwischen denen Sie sich heute 
entscheiden dürfen, jeweils sind. Hierzu sollen die Verkaufszahlen des Teams, die Effektivität der Arbeitsabläufe 
sowie die Zufriedenheit und Motivation der Mitarbeiter\*innen erhoben werden. 
Dies geschieht routinemäßig als Qualitätssichernde Maßnahme.<br><br>

"""

choice_old = """
<br>
<strong><p style="text-align: center; font-size:26px">Wählen Sie eine*n Kandidat*in als Abteilungsleitung</p></strong><br><br>

Bitte wählen Sie nun die\*den Kandidat\*in, die\*den Sie am liebsten als Abteilungsleitung hätten. Sie haben die Möglichkeit,
zu jeder Beschreibung zurückzugehen, um sie noch einmal anzusehen.<br><br>

Bitte wählen Sie eine Antwortmöglichkeit aus.<br><br>

"""

choice_new = """
<br>
<strong><p style="text-align: center; font-size:26px">Wählen Sie eine*n Kandidat*in als Abteilungsleitung</p></strong><br><br>

Bitte wählen Sie nun - unter Berücksichtigung aller vorhandenen Informationen über die Kandidat\*innen und die Unternehmenssituation -
die\*den Kandidat\*in, die\*den Sie am liebsten als Abteilungsleitung hätten.<br>
Sie haben die Möglichkeit, zurückzugehen und sich die Beschreibung der Situation  und der Kandidat\*innen noch einmal anzusehen.<br><br>

Bitte wählen Sie eine Antwortmöglichkeit aus.<br><br>

"""

rating_mueller_instruction = """
<br>
Bitte bewerten Sie im Folgenden die Kandidat*innen, die Ihnen vorgestellt wurden. Sie haben die Möglichkeit,
zu jeder Beschreibung zurückzugehen, um sie noch einmal anzusehen.<br>
Zur Beantwortung der Fragen steht Ihnen ein Antwortformat in 7 Stufe zur Verfügung von "trifft überhaupt nicht zu" (1) 
bis "trifft vollkommen zu" (7).<br>
Bitte antworten Sie spontan. Es gibt keine richtigen oder falschen Antworten.<br><br>

<strong><p style="font-size:20px; text-align:center">Bewertung:  B. Müller</p></strong><br><br>

"""

rating_schmitt_instruction = """
<br>
Bitte bewerten Sie im Folgenden die Kandidat*innen, die Ihnen vorgestellt wurden. Sie haben die Möglichkeit,
zu jeder Beschreibung zurückzugehen, um sie noch einmal anzusehen.<br>
Zur Beantwortung der Fragen steht Ihnen ein Antwortformat in 7 Stufe zur Verfügung von "trifft überhaupt nicht zu" (1) 
bis "trifft vollkommen zu" (7).<br>
Bitte antworten Sie spontan. Es gibt keine richtigen oder falschen Antworten.<br><br>

<strong><p style="font-size:20px; text-align:center">Bewertung: A. Schmitt</p></strong><br><br>

"""

pref1 = """Ich glaube, dass ich auf einem hohen Leistungsniveau unter dieser Person arbeiten würde."""
pref2 = """Ich glaube, dass es mir gefallen würde, mit dieser Person zu arbeiten."""
pref3 = """Ich glaube, dass ich mit dieser Person auskommen würde."""
pref4 = """Ich glaube, dass ich diese Person bewundern würde."""
pref5 = """Ich glaube, dass der Arbeitsstil dieser Person zu meinem eigenen passen würde."""
pref6 = """Ich glaube, dass diese Person meiner idealen Abteilungsleitung ähnlich ist."""

quali1 = """Ich würde dieser Person folgen."""
quali2 = """Diese Person ist eine potentielle Abteilungsleitung."""
quali3 = """Mit dieser Person als Abteilungsleitung ist es möglich, das bestmögliche Ergebnis zu erzielen."""
quali4 = """Diese Person ist überzeugend."""
quali5 = """Diese Person ist kompetent."""
quali6 = """Diese Person ist verlässlich."""
quali7 = """Diese Person ist vertrauenswürdig."""
quali8 = """Diese Person ist für die Position der Abteilungsleitung geeignet."""

reason_open = """
Aus welchen Gründen haben Sie sich für die von Ihnen ausgewählte Führungsperson als Abteilungsleitung entschieden?
"""

suspicion_check = """
Was glauben Sie, war das Ziel dieser Studie?
"""

comments = """
Haben Sie noch weitere Anmerkungen?
"""

mc_1 = """
Bitte geben Sie an, wie kritisch Sie die eingangs beschriebene Situation für sich persönlich empfinden würden, wenn Sie Mitarbeiter*in in diesem Unternehmen wären.
"""

mc_2 = """
Wie viel Druck würden Sie persönlich empfinden, wenn Sie sich als Mitarbeiter*in eines Unternehmens in der eingangs beschriebenen Situation befinden würden?
"""

# Self-reported single item (SRSI) indicator Meade and Craig (2012) and Ward and Pond (2015)
srsi = """
Für diese Studie ist es von entscheidender Bedeutung, dass wir nur Antworten von 
Personen einbeziehen, die ihre volle Aufmerksamkeit dieser Studie gewidmet haben. 
Andernfalls könnten jahrelange Bemühungen (die der Forscher\*innen und die der anderen 
Teilnehmer\*innen) zunichte gemacht werden. Ihre Angabe wirkt sich nicht auf Ihre Teilnahme an 
der Verlosung oder Ihre Gewinnchancen aus. 
"""

srsi_question = """
<b>Sollten wir Ihrer ehrlichen Meinung nach Ihre Daten in unseren Analysen dieser Studie 
verwenden?</b><br>
"""

debriefing_text = """
<br>
Auf dieser Seite erfahren Sie mehr über die Forschungsfrage hinter dem Experiment.<br>

Mit dieser Untersuchung möchten wir zwei Fragen untersuchen:<br><br>

<b>1. Beeinflusst die Unternehmenssituation, welche Führungsperson gewählt wird?</b><br>

Um diese Frage zu beantworten, werden alle Teilnehmer\*innen gleich zu Beginn des Experiments zufällig in eine von zwei 
Gruppen eingeteilt. Auch Sie wurden zu Beginn des Experiments zufällig in eine der zwei Gruppen eingeteilt. Die eine Gruppe 
bekam eine unkritische, sehr positive Unternehmenssituation geschildert. Die andere Gruppe bekam eine kritische, sehr negative
Unternehmenssituation geschildert. Beiden Gruppen stand ein\*e aufgabenorientierte\*r und ein\*e mitarbeiterorientierte\*r Kandidat\*in
zur Auswahl.<br><br>

<b>2. Beeinflusst die Gestaltung des Online-Experiments, ob der Einfluss der Unternehmenssituation auf die Wahl der 
Führungspersonen gefunden wird?</b><br>
Diese Forschungsfrage geht auf die Tatsache zurück, dass der Einfluss der Unternehmenssituation auf die Auswahl der 
Führungspersonen in vergangen Experimenten mal gefunden wurde und mal nicht. Gefunden wurde er z.B. in einem Laborexperiment, 
in Online-Experimenten wie diesem wurde er bisher nicht gefunden.<br>
Experimente, die online stattfinden, zeichnen sich unter anderem dadurch aus, dass die Teilnehmer\*innen häufiger Ablenkungen 
ausgesetzt sind als Teilnehmer\*innen in einem Labor-Experiment und dementsprechend größere Schwierigkeiten haben, den Aufgaben ihre volle Aufmerksamkeit zu schenken. Es 
könnte also sein, dass aus diesem Grund in Online-Experimenten bisher keine Evidenz über den Einfluss der 
Unternehmenssituation gefunden wurde.<br>
Auch zur Beantwortung dieser Frage werden wieder alle Teilnehmer\*innen zu Beginn des Experiments zufällig einer von zwei 
Gruppen zugeteilt. Die eine Hälfte bearbeitet die bisherige Variante des Experiments, die andere Hälfte bearbeitet eine 
veränderte Version, in der wir versuchen, die Aufmerksamkeit der Teilnehmer\*innen stärker auf die 
relevanten Informationen zu lenken. <br><br>

"""

end_text = """
Die Erhebung ist nun abgeschlossen.

Für Nutzer\*innen von SurveyCircle (www.surveycircle.com) lautet der Survey Code: 

<b>KRTU-69RB-D3NZ-LTQ2</b>

Sie können diese Seite nun schließen.
"""


registration_selection_content = dict(
    title="Vergütung",
    statustext="Klicken Sie auf 'Weiter', wenn Sie eine Auswahl getroffen haben.",
    instr_selection="<b>Folgende Vergütungsoptionen stehen zur Auswahl:</b>",
    instr_choice="Bitte entscheiden Sie sich für eine Vergütungsoption",
    # The following option needs to be set to the number of options
    # in this dictionary. There can be more options in the dictionary
    # than are shown on the page. You can add configuration blocks for
    # more options and update the available_options setting, whenever
    # necessary
    available_options=5,
    show_option_1=True,
    option_1_instruction="<u>Teilnahme an der Verlosung: </u><br>"
                         "Wie zu Beginn der Studie angekündigt, die Chance auf einen "
                         "Geldgewinn von bis zu 150 Euro. Um an der Verlosung teilzunehmen, benötigen "
                         "wir Ihre E-Mailadresse, um Sie im Gewinnfall zu informieren "
                         "und dann in einem zweiten Schritt notwendige Informationen "
                         "zur Überweisung des Gewinnbetrags zu erfragen. Die von Ihnen "
                         "angegebene E-Mailadresse wird selbstverständlich vertraulich "
                         "behandelt und dient ausschließlich Ihrer Benachrichtigung im "
                         "Gewinnfall.",
    option_1_label="Verlosung",
    option_1_register_name=True,
    option_1_register_birth_date=False,
    option_1_register_email=True,
    option_1_register_phone=False,
    option_1_register_iban=False,
    option_1_register_address=False,
    option_1_register_various=False,
    option_1_register_payout=False,

    show_option_2=True,
    option_2_instruction="<u>Verlosung & Versuchspersonen-Stunden: </u><br>"
                         "Zusätzlich zur Teilnahme an der Geldverlosung haben Sie als "
                         "Göttinger Psychologie-Student*in die Möglichkeit, sich die "
                         "Teilnahme mit 0,5 Versuchspersonenstunden vergüten zu lassen."
                         " Sofern Sie sich für diese Vergütungsoption entscheiden, "
                         "benötigen wir auf der nächsten Seite die Eingabe persönlicher"
                         " Informationen (Matrikelnummer, Name, Vorname, "
                         "E-Mail-Adresse). Die von Ihnen angegebenen Informationen "
                         "werden vertraulich behandelt und dienen ausschließlich der "
                         "Ausstellung ihrer Versuchspersonenstunden.",
    option_2_label="Verlosung & VP-Stunde",
    option_2_register_name=True,
    option_2_register_birth_date=False,
    option_2_register_email=True,
    option_2_register_phone=False,
    option_2_register_iban=False,
    option_2_register_address=False,
    option_2_register_various=True,
    option_2_register_payout=False,

    show_option_3=True,
    option_3_instruction="<u>Keine Verlosungs-Teilnahme</u><br>"
                         "Sie können die Teilnahme an der Verlosung auch ablehnen. In "
                         "diesem Fall werden keine weiteren persönlichen Informationen "
                         "erfragt.",
    option_3_label="Teilnahme ablehnen",
    option_3_register_name=False,
    option_3_register_birth_date=False,
    option_3_register_email=False,
    option_3_register_phone=False,
    option_3_register_iban=False,
    option_3_register_address=False,
    option_3_register_various=False,
    option_3_register_payout=False,

    show_option_4=False,
    option_4_instruction="<b>4. Spende: </b>"
                         "Bei der Auswahl dieser Vergütungsoption, werden keinerlei persönliche"
                         "Angaben benötigt. Ein Pauschalbetrag von X € wird an Y pro Auswahl dieser"
                         "Option gespendet.",
    option_4_label="4. Spende",
    option_4_register_name=True,
    option_4_register_birth_date=False,
    option_4_register_email=True,
    option_4_register_phone=False,
    option_4_register_iban=False,
    option_4_register_address=False,
    option_4_register_various=False,
    option_4_register_payout=False,

    show_option_5=False,
    option_5_instruction="This is the instruction for option 5.",
    option_5_label="Itemlabel Option 5",
    option_5_register_name=True,
    option_5_register_birth_date=False,
    option_5_register_email=True,
    option_5_register_phone=False,
    option_5_register_iban=False,
    option_5_register_address=False,
    option_5_register_various=False,
    option_5_register_payout=False,
)

registration_page_content = dict(
    title="Registrierung",
    statustext="Um Ihre Registrierung zu abzuschließen, klicken Sie auf 'Weiter'.",
    instr_no_registration="Wir benötigen keine persönlichen Daten von Ihnen. "
                          "Sie können auf 'Weiter' klicken.",
    instr_registration="Bitte geben Sie die folgenden persönlichen Informationen ein.",
    first_name_instr="Bitte geben Sie Ihren Vornamen ein",
    last_name_instr="Bitte geben Sie Ihren Nachnamen ein",
    birth_date_instr="Bitte geben Sie Ihr Geburtsdatum ein",
    birth_date_pattern=r"^(0[1-9]|[12][0-9]|3[01])[-/.](0[1-9]|1[012])[-/.](19|20)\d\d$",
    birth_date_suffix="TT.MM.JJJJ",
    birth_date_match_hint="Dies ist der Match-Hinweis für das Feld Geburtsdatum.",
    email_instr="Bitte geben Sie Ihre E-Mail-Adresse ein",
    email_pattern=r"[^@]+@[^@]+\.[^@]+",
    email_match_hint="Bitte geben Sie eine gültige E-Mail-Adresse ein.",
    iban_instr="Bitte geben Sie Ihre IBAN ein",
    iban_pattern=r"^[A-Z]{2}[0-9]{2}(?:[ ]?[0-9]{4}){4}(?:[ ]?[0-9]{1,2})?$",
    iban_match_hint="Fehler: Bitte überprüfen Sie Ihre Eingabe.",
    bic_instr="Bitte geben Sie Ihren BIC ein",
    bic_pattern=r"^[a-zA-Z]{6}[0-9a-zA-Z]{2}([0-9a-zA-Z]{3})?$",
    bic_match_hint="Fehler: Bitte überprüfen Sie Ihre Eingabe.",
    tax_office_instr="Bitte geben Sie den Sitz Ihres Finanzamtes an.",
    phone_instr="Bitte geben Sie Ihre Telefonnummer ein",
    phone_pattern=r"^\+?(?:[0-9]\x20?){6,14}[0-9]$",
    phone_match_hint="Fehler: Bitte überprüfen Sie Ihre Eingabe.",
    street_instr="Bitte geben Sie den Straßennamen ein",
    house_number_instr="Bitte geben Sie die Hausnummer ein",
    postal_code_instr="Bitte geben Sie die Postleitzahl ein",
    postal_code_pattern=r"(?i)^[a-z0-9][a-z0-9\- ]{0,10}[a-z0-9]$",
    postal_code_match_hint="Fehler: Bitte überprüfen Sie Ihre Eingabe.",
    city_instr="Bitte geben Sie den Stadtnamen ein",
    country_instr="Bitte geben Sie den Ländernamen ein",
    various_instr="Bitte geben Sie Ihre Matrikelnummer ein",
    various_pattern=r"^..*$",  # Anything but empty
    various_match_hint="Fehler: Bitte überprüfen Sie Ihre Eingabe.",
    privacy_info="This is a dummy text for privacy information",
    repeated_title="Anscheinend haben Sie bereits an dem Experiment teilgenommen",
    repeated_text="This is a dummy text for the repeated participation page",
    repeated_participation_title="Erneute Teilnahme detektiert",
    repeated_participation_icon="times-circle",
    repeated_participation_message="Es tut uns leid, aber eine wiederholte Teilnahme an diesem "
                                   "Experiment ist nicht erlaubt. Ihre persönlichen Daten werden "
                                   "nicht gespeichert",
)



