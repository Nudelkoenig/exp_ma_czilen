"""
You can run the experiment by executing the following command in a 
terminal from inside the experiment directory::

    $ alfred3 run

Refer to the alfred documentation for more guidance.
"""

import alfred3 as al
from thesmuggler import smuggle


# External Sources

content = smuggle("files/content.py")
informed_consent = smuggle("files/informed_consent.py")
registration = smuggle("files/exp_registration.py")
screening = smuggle("files/exp_screening.py")

# Experiment Code
exp = al.Experiment()


@exp.setup
def setup(exp):
    # Set custom page count for progress_bar
    exp.progress_bar = al.ProgressBar(
        show_text=True, bar_height="15px", progress_base="pages", n_pages=19
    )

    randomizer = al.ListRandomizer(("old_lp_leadera_consfirst", 4), ("old_hp_leadera_consfirst", 4),
                                   ("old_lp_leaderb_consfirst", 1), ("old_hp_leaderb_consfirst", 2),
                                   ("old_lp_leadera_isfirst", 1), ("old_hp_leadera_isfirst", 6),
                                   ("old_lp_leaderb_isfirst", 2), ("old_hp_leaderb_isfirst", 1),
                                   ("new_lp_leadera_consfirst", 1), ("new_hp_leadera_consfirst", 4),
                                   ("new_lp_leaderb_consfirst", 1), ("new_hp_leaderb_consfirst", 1),
                                   ("new_lp_leadera_isfirst", 1), ("new_hp_leadera_isfirst", 6),
                                   ("new_lp_leaderb_isfirst", 4), ("new_hp_leaderb_isfirst", 6),
                                   exp=exp, inclusive=True, respect_version=True
                                   )

    exp.condition = randomizer.get_condition()
    print(exp.condition)
    exp.log.warning(exp.condition)

@exp.member
class ExperimentStart(al.ForwardOnlySection):
    def on_exp_access(self):
        landing_page = al.Page(
            name='landing_page',
            title='Herzlich Willkommen zur Studie'
        )

        landing_page += al.Text(
            content.welcome_text
        )
        landing_page += al.Alert(
            category="info",
            text="Hinweis: Bitte verwenden Sie für die Navigation durch diese Online-Studie ausschließlich die "
                 "Navigationsschaltfächen des Experiments! Die Verwendung der Navigationselemente Ihres Browers sorgt "
                 "dafür, dass Ihre Daten möglicherweise nicht gespeichert werden können! <br><br>"
                 "<i> Bitte klicken Sie auf 'Weiter', um die Studie zu starten. </i>",
        )

        self += landing_page

        consent_page = informed_consent.InformedConsent(
            content=content.informed_consent_content,
            info_sheet_path=self.exp.subpath("files/info_sheet.pdf"),
            name="informed_consent"
        )

        self += consent_page

        self += screening.ScreeningPage(
            mortimer_url="https://alfredo3.psych.bio.uni-goettingen.de/mortimer3",
            content=content.screening_page_content,
            part_check_filter= {"pretest_sebklin": {"exp_id": "6086de4b368811a9f0b53076"},
                         "pretest_boejul": {"exp_id": "609b992f6cc82b13cf07c8e6"},
                         "pretest_boejul2": {"exp_id": "60ba2e539b999008abee4c55"},
                         "BA_sebklin": {"exp_id": "60c21b373775b7ee388b8d8b"},
                         "MA_boejul": {"exp_id": "60d04dd40bc182be9e534d17"},
                         "follower_preferences_5": {"exp_id": "60c9ec96cb254c0121c3196a"}}
        )

@exp.member
class TaskSection(al.Section):
    def validate_on_backward(self):
        pass
    allow_forward = True
    allow_backward = True
    allow_jumpfrom = False
    allow_jumpto = False

    def on_exp_access(self):

        Instructionpage = al.Page(name="instruction_page", title="Zum Ablauf der Studie:")

        old_flow_instr = al.Text(content.flow_info_old)

        new_flow_instr = al.Text(content.flow_info_new)

        if self.exp.condition in ["old_lp_leadera_consfirst", "old_hp_leadera_consfirst", "old_lp_leaderb_consfirst", "old_hp_leaderb_consfirst", "old_lp_leadera_isfirst", "old_hp_leadera_isfirst", "old_lp_leaderb_isfirst", "old_hp_leaderb_isfirst"]:
            Instructionpage += old_flow_instr
        elif self.exp.condition in ["new_lp_leadera_consfirst", "new_hp_leadera_consfirst", "new_lp_leaderb_consfirst", "new_hp_leaderb_consfirst", "new_lp_leadera_isfirst", "new_hp_leadera_isfirst", "new_lp_leaderb_isfirst", "new_hp_leaderb_isfirst"]:
            Instructionpage += new_flow_instr

        Scenariopage = al.Page(name="scenario_page", title="Beschreibung der Ausgangssituation")

        old_lp_instr = al.Text(content.corp_sit_low_old)
        old_hp_instr = al.Text(content.corp_sit_high_old)

        new_lp_instr = al.Text(content.back_info_low)
        new_hp_instr = al.Text(content.back_info_high)

        if self.exp.condition in ["old_lp_leadera_consfirst", "old_lp_leaderb_consfirst", "old_lp_leadera_isfirst", "old_lp_leaderb_isfirst"]:
            Scenariopage += old_lp_instr
        elif self.exp.condition in ["old_hp_leadera_consfirst", "old_hp_leaderb_consfirst", "old_hp_leadera_isfirst", "old_hp_leaderb_isfirst"]:
            Scenariopage += old_hp_instr
        elif self.exp.condition in ["new_lp_leadera_consfirst", "new_lp_leaderb_consfirst", "new_lp_leadera_isfirst", "new_lp_leaderb_isfirst"]:
            Scenariopage += new_lp_instr
        elif self.exp.condition in ["new_hp_leadera_consfirst", "new_hp_leaderb_consfirst", "new_hp_leadera_isfirst", "new_hp_leaderb_isfirst"]:
            Scenariopage += new_hp_instr


        Profilpage = al.Page(name="Profil_page", title="Beschreibung der Abteilungsleiter*innen. <br> Profil 1")
        #Profilpage += al.Text(text=content.instruction_profil2, position="center")

        Profilpage2 = al.Page(name="Profil_page2", title="Beschreibung der Abteilungsleiter*innen. <br> Profil 2")
        #Profilpage2 += al.Text(text=content.instruction_profil2, position="center")

        profil_a_high_c = al.Text(text=content.profile_consi_schmitt, name=f"profil_a_high_c")
        profil_a_high_is = al.Text(text=content.profile_ini_schmitt, name=f"profil_a_high_is")
        profil_b_high_c = al.Text(text=content.profile_consi_mueller, name=f"profil_b_high_c")
        profil_b_high_is = al.Text(text=content.profile_ini_mueller, name=f"profil_b_high_is")

        name_mueller = al.Text(text=content.name_mueller, name=f"name_mueller")
        name_schmitt = al.Text(text=content.name_schmitt, name=f"name_schmitt")

        image_mueller = al.Image(
            path=self.exp.path / "files/Person14.jpg",
            font_size=8,
            name=f"image_a",
            align="center",
            width="narrow"
        )

        image_schmitt = al.Image(
            path=self.exp.path / "files/Person15.jpg",
            font_size=8,
            name=f"image_b",
            align="center",
            width="narrow"
        )

        choice_labels_a = [
            "A. Schmitt",
            "B. Müller",
        ]

        choice_labels_b = [
            "B. Müller",
            "A. Schmitt",
        ]

        Choicepage = al.Page(name="choice", title="Auswahl einer Abteilungsleitung")

        Ratingpage1 = al.Page(name="rating1", title="Beurteilung der Abteilungsleiter*innen")

        Ratingpage2 = al.Page(name="rating2", title="Beurteilung der Abteilungsleiter*innen")

        Business_info_page = al.Page(name="business_info_page", title="Beschreibung der Unternehmenssituation")


        if self.exp.condition == "old_lp_leadera_consfirst":
            Profilpage += al.Stack(name_schmitt, image_schmitt)
            Profilpage += profil_a_high_c
            Profilpage2 += al.Stack(name_mueller, image_mueller)
            Profilpage2 += profil_b_high_is
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_schmitt, image_mueller)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_a,
                name="choice",
                force_input=True,
                align="center",
            description="Leader choice: Participants select which of the two leaders they would want to be their "
                        "supervisor."
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)

        elif self.exp.condition == "old_lp_leadera_isfirst":
            Profilpage += al.Stack(name_schmitt, image_schmitt)
            Profilpage += profil_a_high_is
            Profilpage2 += al.Stack(name_mueller, image_mueller)
            Profilpage2 += profil_b_high_c
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_schmitt, image_mueller)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)

        elif self.exp.condition == "old_lp_leaderb_consfirst":
            Profilpage += al.Stack(name_mueller, image_mueller)
            Profilpage += profil_b_high_c
            Profilpage2 += al.Stack(name_schmitt, image_schmitt)
            Profilpage2 += profil_a_high_is
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_mueller, image_schmitt)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)

        elif self.exp.condition == "old_lp_leaderb_isfirst" :
            Profilpage += al.Stack(name_mueller, image_mueller)
            Profilpage += profil_b_high_is
            Profilpage2 += al.Stack(name_schmitt, image_schmitt)
            Profilpage2 += profil_a_high_c
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_mueller, image_schmitt)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)

        elif self.exp.condition == "old_hp_leadera_consfirst":
            Profilpage += al.Stack(name_schmitt, image_schmitt)
            Profilpage += profil_a_high_c
            Profilpage2 += al.Stack(name_mueller, image_mueller)
            Profilpage2 += profil_b_high_is
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_schmitt, image_mueller)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)

        elif self.exp.condition == "old_hp_leadera_isfirst":
            Profilpage += al.Stack(name_schmitt, image_schmitt)
            Profilpage += profil_a_high_is
            Profilpage2 += al.Stack(name_mueller, image_mueller)
            Profilpage2 += profil_b_high_c
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_schmitt, image_mueller)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)

        elif self.exp.condition == "old_hp_leaderb_consfirst":
            Profilpage += al.Stack(name_mueller, image_mueller)
            Profilpage += profil_b_high_c
            Profilpage2 += al.Stack(name_schmitt, image_schmitt)
            Profilpage2 += profil_a_high_is
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_mueller, image_schmitt)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)

        elif self.exp.condition == "old_hp_leaderb_isfirst":
            Profilpage += al.Stack(name_mueller, image_mueller)
            Profilpage += profil_b_high_is
            Profilpage2 += al.Stack(name_schmitt, image_schmitt)
            Profilpage2 += profil_a_high_c
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_mueller, image_schmitt)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)

        elif self.exp.condition == "new_lp_leadera_consfirst":
            Profilpage += al.Stack(name_schmitt, image_schmitt)
            Profilpage += profil_a_high_c
            Profilpage2 += al.Stack(name_mueller, image_mueller)
            Profilpage2 += profil_b_high_is
            Business_info_page += al.Text(content.corp_sit_low_new)
            Choicepage += al.Text(text=content.choice_new)
            Choicepage += al.Row(image_schmitt, image_mueller)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)

        elif self.exp.condition == "new_lp_leadera_isfirst":
            Profilpage += al.Stack(name_schmitt, image_schmitt)
            Profilpage += profil_a_high_is
            Profilpage2 += al.Stack(name_mueller, image_mueller)
            Profilpage2 += profil_b_high_c
            Business_info_page += al.Text(content.corp_sit_low_new)
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_schmitt, image_mueller)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)

        elif self.exp.condition == "new_lp_leaderb_consfirst":
            Profilpage += al.Stack(name_mueller, image_mueller)
            Profilpage += profil_b_high_c
            Profilpage2 += al.Stack(name_schmitt, image_schmitt)
            Profilpage2 += profil_a_high_is
            Business_info_page += al.Text(content.corp_sit_low_new)
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_mueller, image_schmitt)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)

        elif self.exp.condition == "new_lp_leaderb_isfirst":
            Profilpage += al.Stack(name_mueller, image_mueller)
            Profilpage += profil_b_high_is
            Profilpage2 += al.Stack(name_schmitt, image_schmitt)
            Profilpage2 += profil_a_high_c
            Business_info_page += al.Text(content.corp_sit_low_new)
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_mueller, image_schmitt)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)

        elif self.exp.condition == "new_hp_leadera_consfirst":
            Profilpage += al.Stack(name_schmitt, image_schmitt)
            Profilpage += profil_a_high_c
            Profilpage2 += al.Stack(name_mueller, image_mueller)
            Profilpage2 += profil_b_high_is
            Business_info_page += al.Text(content.corp_sit_high_new)
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_schmitt, image_mueller)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)

        elif self.exp.condition == "new_hp_leadera_isfirst":
            Profilpage += al.Stack(name_schmitt, image_schmitt)
            Profilpage += profil_a_high_is
            Profilpage2 += al.Stack(name_mueller, image_mueller)
            Profilpage2 += profil_b_high_c
            Business_info_page += al.Text(content.corp_sit_high_new)
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_schmitt, image_mueller)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)

        elif self.exp.condition == "new_hp_leaderb_consfirst":
            Profilpage += al.Stack(name_mueller, image_mueller)
            Profilpage += profil_b_high_c
            Profilpage2 += al.Stack(name_schmitt, image_schmitt)
            Profilpage2 += profil_a_high_is
            Business_info_page += al.Text(content.corp_sit_high_new)
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_mueller, image_schmitt)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)

        elif self.exp.condition == "new_hp_leaderb_isfirst":
            Profilpage += al.Stack(name_mueller, image_mueller)
            Profilpage += profil_b_high_is
            Profilpage2 += al.Stack(name_schmitt, image_schmitt)
            Profilpage2 += profil_a_high_c
            Business_info_page += al.Text(content.corp_sit_high_new)
            Choicepage += al.Text(text=content.choice_old)
            Choicepage += al.Row(image_mueller, image_schmitt)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(al.Text(text=content.rating_mueller_instruction), image_mueller)
            Ratingpage2 += al.Stack(al.Text(text=content.rating_schmitt_instruction), image_schmitt)

        rating_labels = ["<b>1</b> <br> trifft überhaupt nicht zu",
            "2",
            "3",
            "4",
            "5",
            "6",
            "<b>7</b> <br> trifft vollkommen zu "]

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.pref1, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="preference1_1",
            force_input=True,
            align="center",
            description="Preference rating leader 1: Ich glaube, dass ich auf einem hohen Leistungsniveau unter dieser"
                        " Person arbeiten würde."
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.pref2, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="preference1_2",
            force_input=True,
            align="center",
            description="Preference rating leader 1: Ich glaube, dass es mir gefallen würde, mit dieser Person zu "
                        "arbeiten."
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.pref3, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="preference1_3",
            force_input=True,
            align="center",
            description="Preference rating leader 1: Ich glaube, dass ich mit dieser Person auskommen würde."
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.pref4, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="preference1_4",
            force_input=True,
            align="center",
            description="Preference rating leader 1: Ich glaube, dass ich diese Person bewundern würde."
        )


        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.pref5, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="preference1_5",
            force_input=True,
            align="center",
            description="Preference rating leader 1: Ich glaube, dass der Arbeitsstil dieser Person zu meinem eigenen "
                        "passen würde."
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.pref6, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="preference1_6",
            force_input=True,
            align="center",
            description="Preference rating leader 1: Ich glaube, dass diese Person meiner idealen Abteilungsleitung "
                        "ähnlich ist."
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali1, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification1_1",
            force_input=True,
            align="center",
            description="Qualification rating leader 1: Ich würde dieser Person folgen."
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali2, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification1_2",
            force_input=True,
            align="center",
            description="Qualification rating leader 1: Diese Person ist eine potentielle Abteilungsleitung."
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali3, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification1_3",
            force_input=True,
            align="center",
            description="Qualification rating leader 1: Mit dieser Person als Abteilungsleitung ist es möglich, das"
                        " bestmögliche Ergebnis zu erzielen."
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali4, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification1_4",
            force_input=True,
            align="center",
            description="Qualification rating leader 1: Diese Person ist überzeugend."
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali5, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification1_5",
            force_input=True,
            align="center",
            description="Qualification rating leader 1: Diese Person ist kompetent."
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali6, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification1_6",
            force_input=True,
            align="center",
            description="Qualification rating leader 1: Diese Person ist verlässlich."
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali7, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification1_7",
            force_input=True,
            align="center",
            description="Qualification rating leader 1: Diese Person ist vertrauenswürdig."
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali8, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification1_8",
            force_input=True,
            align="center",
            description="Qualification rating leader 1: Diese Person ist für die Position der Abteilungsleitung "
                        "geeignet."
        )
        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.pref1, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="preference2_1",
            force_input=True,
            align="center",
            description="Preference rating leader 2: Ich glaube, dass ich auf einem hohen Leistungsniveau unter dieser"
                        " Person arbeiten würde."
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.pref2, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="preference2_2",
            force_input=True,
            align="center",
            description="Preference rating leader 2: Ich glaube, dass es mir gefallen würde, mit dieser Person zu "
                        "arbeiten."
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.pref3, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="preference2_3",
            force_input=True,
            align="center",
            description="Preference rating leader 2: Ich glaube, dass ich mit dieser Person auskommen würde."
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.pref4, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="preference2_4",
            force_input=True,
            align="center",
            description="Preference rating leader 2: Ich glaube, dass ich diese Person bewundern würde."
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.pref5, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="preference2_5",
            force_input=True,
            align="center",
            description="Preference rating leader 2: Ich glaube, dass der Arbeitsstil dieser Person zu meinem eigenen "
                        "passen würde."
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.pref6, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="preference2_6",
            force_input=True,
            align="center",
            description="Preference rating leader 2: Ich glaube, dass diese Person meiner idealen Abteilungsleitung "
                        "ähnlich ist."
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali1, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification2_1",
            force_input=True,
            align="center",
            description="Qualification rating leader 2: Ich würde dieser Person folgen."
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali2, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification2_2",
            force_input=True,
            align="center",
            description="Qualification rating leader 2: Diese Person ist eine potentielle Abteilungsleitung."
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali3, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification2_3",
            force_input=True,
            align="center",
            description="Qualification rating leader 2: Mit dieser Person als Abteilungsleitung ist es möglich, das"
                        " bestmögliche Ergebnis zu erzielen."
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali4, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification2_4",
            force_input=True,
            align="center",
            description="Qualification rating leader 2: Diese Person ist überzeugend."
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali5, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification2_5",
            force_input=True,
            align="center",
            description="Qualification rating leader 2: Diese Person ist kompetent."
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali6, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification2_6",
            force_input=True,
            align="center",
            description="Qualification rating leader 2: Diese Person ist verlässlich."
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali7, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification2_7",
            force_input=True,
            align="center",
            description="Qualification rating leader 2: Diese Person ist vertrauenswürdig."
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali8, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification2_8",
            force_input=True,
            align="center",
            description="Qualification rating leader 2: Diese Person ist für die Position der Abteilungsleitung "
                        "geeignet."
        )


        if self.exp.condition in ["old_lp_leadera_consfirst", "old_hp_leadera_consfirst", "old_lp_leaderb_consfirst",
                                  "old_hp_leaderb_consfirst", "old_lp_leadera_isfirst", "old_hp_leadera_isfirst",
                                  "old_lp_leaderb_isfirst", "old_hp_leaderb_isfirst"]:
            self += Instructionpage
            self += Scenariopage
            self += Profilpage
            self += Profilpage2
            self += Choicepage
            self += Ratingpage1
            self += Ratingpage2

            self.exp.log.warning("old flow")

        elif self.exp.condition in ["new_lp_leadera_consfirst", "new_hp_leadera_consfirst", "new_lp_leaderb_consfirst",
                                    "new_hp_leaderb_consfirst", "new_lp_leadera_isfirst", "new_hp_leadera_isfirst",
                                    "new_lp_leaderb_isfirst", "new_hp_leaderb_isfirst"]:
            self += Instructionpage
            self += Profilpage
            self += Profilpage2
            self += Business_info_page
            self += Choicepage
            self += Ratingpage1
            self += Ratingpage2

            self.exp.log.warning("new flow")

@exp.member
class FQSection(al.Section):
    allow_forward = True
    allow_backward = False
    allow_jumpfrom = False
    allow_jumpto = False


@exp.member(of_section="FQSection")
class Reasonpage(al.Page):
    name = "reason"
    title = "Begründung der Wahl"

    def on_exp_access(self):

        self += al.TextArea(
            toplab=content.reason_open,
            name="reason_choice_open",
            force_input=True,
            description="Participants reason behind their choice of a certain leader"
        )


@exp.member(of_section="FQSection")
class Suspicionpage(al.Page):
    name = "suspicion_check"
    title = "Abschlussfragen 1"

    def on_exp_access(self):

        self += al.TextArea(
            toplab=content.suspicion_check,
            name="suspicion_open",
            force_input=True,
            description="Supicion check: What participants felt, was the purpose of the experiment"
        )

        self += al.Hline()

        self += al.TextArea(
            toplab=content.comments,
            name="comments",
            force_input=False,
            description="Further comments by the participants"
        )

@exp.member(of_section="FQSection")
class MCpage(al.Page):
    name = "manipulationchecks"
    title = "Abschlussfragen 2"

    def on_exp_access(self):

        self += al.Text(text = f"Am Anfang der Studie wurden Sie gebeten, sich in die Rolle eines*einer Angestellten"
                               f" hineinzuversetzen. Bitte erinnern Sie sich nochmal an die dort "
                               f"beschriebene der Unternehmenssituation zurück und beantworten Sie dann die folgenden "
                               f"Fragen.")

        self += al.Hline()

        self += al.BarLabels(
            toplab=content.mc_1, button_style="btn-outline-white"
        )
        choice_labels = [
            "<b>gar nicht kritisch</b><br>1",
            "2",
            "3",
            "4",
            "<b>sehr kritisch</b><br>5",
        ]
        self += al.SingleChoiceBar(
            *choice_labels,
            # *choice,
            # toplab=top_labels,
            name="mc_criticality",
            force_input=True,
            align="center",
            description="Manipulation check: How critical participants felt the described situation of the business was"
        )

        self += al.Hline()

        self += al.BarLabels(
            toplab=content.mc_2, button_style="btn-outline-white"
        )
        choice_labels = [
            "<b>gar keinen Druck</b><br>1",
            "2",
            "3",
            "4",
            "<b>sehr viel Druck</b><br>5",
        ]
        self += al.SingleChoiceBar(
            *choice_labels,
            # *choice,
            # toplab=top_labels,
            name="mc_pressure_pers",
            force_input=True,
            align="center",
            description="Manipulation check: How much personal pressure participants would feel in the decribed "
                        "situation"
        )


@exp.member(of_section="FQSection")
class FinalQuestionnaire(al.Page):
    name = "finalquestionnaire"
    title = "Demographische Angaben"

    def on_exp_access(self):
        self += al.BarLabels(
            toplab="1. Bitte wählen Sie das Geschlecht aus, dem Sie sich zugehörig fühlen.", button_style="btn-outline-white"
        )
        choice_list = ["noch nicht ausgewählt", "weiblich", "männlich", "divers"]
        self += al.SingleChoiceList(
            *choice_list,
            name="gender",
            force_input=True,
            description="Participants gender"
        )

        self += al.Hline()
        self += al.BarLabels(
            toplab="2. Bitte geben Sie Ihr Alter an.", button_style="btn-outline-white"
        )
        self += al.NumberEntry(
            suffix="Jahre",
            name="age",
            force_input=True,
            min=16,
            max=120,
            description="Participants age in years"
        )

        self += al.Hline()
        self += al.BarLabels(
            toplab="3. Bitte geben Sie Ihre aktuelle Tätigkeit an. Falls Sie studieren, geben Sie bitte auch Ihr "
                   "Studienfach mit an.", button_style="btn-outline-white"
        )
        self += al.TextEntry(
            force_input=True,
            name="employment",
            description="Participants current occupation/study subject"
        )

        self += al.Hline()
        self += al.BarLabels(
            toplab="4. Bitte geben Sie an, wie lange Sie bisher hauptberuflich einer Erwerbstätigkeit nachgegangen "
                   "sind.", button_style="btn-outline-white"
        )

        self += al.NumberEntry(
            suffix="Jahre",
            name="employment_experience",
            force_input=True,
            min=0,
            max=70,
            description="Participants employment experience in years"
        )
@exp.member
class EndSection(al.Section):
    def validate_on_backward(self):
        pass
    allow_forward = True
    allow_backward = True
    allow_jumpfrom = False
    allow_jumpto = False

    def on_exp_access(self):
        RegSelectionPage = registration.SelectionPage(
            content=content.registration_selection_content,
        )

        RegSelectionPage += al.Alert(
            category="info",
            text="Hinweis: Den Survey-Circle-Code erhalten Sie auf der letzten Seite des Experiments",
        )

        self +=RegSelectionPage

        self += registration.RegistrationPage(
            content=content.registration_page_content,
        )

@exp.member
class FinalSection(al.Section):
    def validate_on_backward(self):
        pass

    allow_forward = True
    allow_backward = False
    allow_jumpfrom = False
    allow_jumpto = False

    def on_exp_access(self):

        srsi_page = al.Page(
            name="srsi",
            title="Abschlussfrage zur Verwendung Ihrer Daten"
        )

        srsi_page += al.Text(
            text=content.srsi,
            width="wide",
            align="center",
        )

        srsi_page += al.Text(
            text=content.srsi_question,
            width="wide",
            align="center",
        )

        srsi_page += al.SingleChoiceButtons(
            "Starke Ablehnung",
            "Ablehnung",
            "Eher Ablehnung",
            "Weder noch",
            "Eher Zustimmung",
            "Zustimmung",
            "Starke Zustimmung",
            name="srsi",
            force_input=True,
            align="center",
            description='Participant quality of data rating. Self-reported single item '
                        '(SRSI) indicator from Meade and Craig (2012) and Ward and '
                        'Pond (2015): Sollten wir Ihrer ehrlichen Meinung nach Ihre '
                        'Daten in unseren Analysen dieser Studie verwenden?'
        )

        self += srsi_page

        debriefing = al.Page(
            name="debriefing_page",
            title="Abschließende Informationen zum Versuch"
        )

        debriefing += al.Text(
            content.debriefing_text
        )

        self += debriefing


@exp.as_final_page
class EndPage(al.Page):
    title = 'Erhebungsende'

    def on_exp_access(self):
        self += al.Text(content.end_text)

        self += al.WebExitEnabler()


if __name__ == "__main__":
    exp.run()