import os
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Set to True for borderless/transparent slide panels by default; False to restore card borders
TB_DEFAULT_NO_PANEL = True

def get_preprogram_slideshow():
    folder = os.path.join(BASE_DIR, "assets", "slideshow")
    if not os.path.isdir(folder):
        return []
    exts = (".jpg", ".jpeg", ".png", ".webp")
    files = sorted(f for f in os.listdir(folder) if f.lower().endswith(exts))
    return [f"../assets/slideshow/{f}" for f in files]

DECKS_CONFIG = [
    # -------------------------------------------------------------------------
    # DECK 00: Program & Opening Ceremonies (Cue Guide Table 0 & Closing Flow)
    # -------------------------------------------------------------------------
    {
        "folder": "00-program-flow",
        "key": "tb-00-program-flow",
        "title": "Program & Opening Ceremonies",
        "category": "ORDER OF CEREMONY & PROGRAM FLOW",
        "subTitle": "Commencement, Grand Red-Carpet Parade of Davao del Norte TB Teams, Keynotes & Commitment Ceremony",
        "slides": [
            {
                "id": 0,
                "type": "title",
                "event": "DAVAO DEL NORTE END TB SUMMIT 2026",
                "subEvent": "Province of Davao del Norte · Provincial Health Office",
                "title": "ORDER OF CEREMONY & PROGRAM FLOW",
                "category": "COMMENCEMENT & CEREMONIES",
                "citation": "“Together, We Can. One Province. One Mission. One Commitment: END TB.”\nNovember 26, 2026 · DAKOTA Function Hall, Timog Avenue, Visayan Village, Tagum City"
            },
            {
                "id": 1,
                "type": "awardee",
                "title": "Davao del Norte Tuberculosis Prevention & Control Program",
                "number": 1,
                "categoryTag": "AVP SHOWCASE",
                "slideshow": get_preprogram_slideshow(),
                "video": "../assets/videos/led_wall_loop.mp4"
            },
            {
                "id": 2,
                "type": "awardee",
                "title": "RAYCHELLE M. ABUDA, RN, MAN",
                "singleLine": True,
                "number": 2,
                "category": "INVOCATION",
                "subtitle": "NTP Nurse Coordinator\nMunicipality of Sto. Tomas, Davao del Norte",
                "categoryTag": "INVOCATION"
            },
            {
                "id": 3,
                "type": "awardee",
                "title": "PHILIPPINE NATIONAL ANTHEM",
                "number": 3,
                "largeTitle": True,
                "categoryTag": "NATIONAL ANTHEM"
            },
            {
                "id": 4,
                "type": "awardee",
                "title": "PHOENIXES DANCE CREW",
                "number": 4,
                "category": "OPENING SALVO",
                "largeTitle": True,
                "categoryTag": "DANCE SALVO"
            },
            {
                "id": 5,
                "type": "section",
                "title": "DAVAO DEL NORTE TB TEAMS",
                "noPanel": True,
                "categoryTag": "GRAND RED-CARPET PARADE"
            },
            {
                "id": 6,
                "type": "awardee",
                "title": "MUNICIPALITY OF ASUNCION",
                "number": 6,
                "category": "GRAND RED-CARPET PARADE",
                "notes": "Dr. John Batacan (MHO) · Dr. Justin Louie Ryan Yumang (TB Medical Coordinator)",
                "categoryTag": "MUNICIPALITY OF ASUNCION",
                "video": "../assets/videos/asuncion.mp4"
            },
            {
                "id": 7,
                "type": "awardee",
                "title": "MUNICIPALITY OF NEW CORELLA",
                "number": 7,
                "category": "GRAND RED-CARPET PARADE",
                "notes": "Dr. Nancy O. Cacayorin (MHO) · Dr. Julius Cloyde Jala (TB Medical Coordinator)",
                "categoryTag": "MUNICIPALITY OF NEW CORELLA",
                "video": "../assets/videos/new_corella.mp4"
            },
            {
                "id": 8,
                "type": "awardee",
                "title": "MUNICIPALITY OF TALAINGOD",
                "number": 8,
                "category": "GRAND RED-CARPET PARADE",
                "notes": "Dr. Ricar Apas (Municipal Health Officer / TB Medical Coordinator)",
                "categoryTag": "MUNICIPALITY OF TALAINGOD",
                "video": "../assets/videos/talaingod.mp4"
            },
            {
                "id": 9,
                "type": "awardee",
                "title": "MUNICIPALITY OF BRAULIO E. DUJALI",
                "number": 9,
                "category": "GRAND RED-CARPET PARADE",
                "notes": "Dr. Cherry Demaala (MHO) · Partner Facility: Davao Penal Prison Infirmary (DAPECOL) Dr. Galileo Mascariña, Jr.",
                "categoryTag": "MUNICIPALITY OF B.E. DUJALI",
                "video": "../assets/videos/b__e__dujali.mp4"
            },
            {
                "id": 10,
                "type": "awardee",
                "title": "MUNICIPALITY OF CARMEN",
                "number": 10,
                "category": "GRAND RED-CARPET PARADE",
                "notes": "Dr. Hannah Katrina Sevilla (MHO) · Dr. Thompson Uy (TB Consultant) · DDNH Carmen (Dr. Ruchille Arrocena) & Carmen Medical Clinic",
                "categoryTag": "MUNICIPALITY OF CARMEN",
                "video": "../assets/videos/carmen.mp4"
            },
            {
                "id": 11,
                "type": "awardee",
                "title": "MUNICIPALITY OF KAPALONG",
                "number": 11,
                "category": "GRAND RED-CARPET PARADE",
                "notes": "Dr. Louelyn Exala (MHO) · DDNH Kapalong (Dr. Jessie Belga) & JA Alegre Medical Clinic",
                "categoryTag": "MUNICIPALITY OF KAPALONG",
                "video": "../assets/videos/kapalong.mp4"
            },
            {
                "id": 12,
                "type": "awardee",
                "title": "MUNICIPALITY OF SAWATA",
                "number": 12,
                "category": "GRAND RED-CARPET PARADE",
                "notes": "Dr. Mercy Asuncion Macasero (MHO) · Partner Facility: DRMC Ward Extension Infirmary",
                "categoryTag": "MUNICIPALITY OF SAWATA",
                "video": "../assets/videos/sawata.mp4"
            },
            {
                "id": 13,
                "type": "awardee",
                "title": "MUNICIPALITY OF STO. TOMAS",
                "number": 13,
                "category": "GRAND RED-CARPET PARADE",
                "notes": "Dr. June P. Lim (MHO) · Bungabong-Sanico, Estela Medical & Pharmacy, Rivera Primary Care, Matutes, Metropolitan Polymedic",
                "categoryTag": "MUNICIPALITY OF STO. TOMAS",
                "video": "../assets/videos/sto__tomas.mp4"
            },
            {
                "id": 14,
                "type": "awardee",
                "title": "ISLAND GARDEN CITY OF SAMAL",
                "number": 14,
                "category": "GRAND RED-CARPET PARADE",
                "notes": "Dr. Dennis Carlos D. Flores (CHO) · Dr. Yap, Dr. Llanos, Dr. Parreño, Dr. Llovers · DDNH Samal (Dr. Valera) & Samal City Jail",
                "categoryTag": "ISLAND GARDEN CITY OF SAMAL",
                "video": "../assets/videos/samal.mp4"
            },
            {
                "id": 15,
                "type": "awardee",
                "title": "PANABO CITY",
                "number": 15,
                "category": "GRAND RED-CARPET PARADE",
                "notes": "Dr. Algae Rose S. Hechanova (CHO) · Dr. Ryan Jae A. Deocampo · Panabo Polymedic, Rivera Medical, Cainglet, Good Shepherd, TADECO Hospital, Panabo City Jail",
                "categoryTag": "CITY OF PANABO",
                "video": "../assets/videos/panabo_city.mp4"
            },
            {
                "id": 16,
                "type": "awardee",
                "title": "TAGUM CITY",
                "number": 16,
                "category": "GRAND RED-CARPET PARADE",
                "notes": "Dr. Arnel D. Florendo (CHO) · Dr. Muhammad Hisham Mackno · DRMC, Tagum Doctors, Tagum Medical City, Aquino, Christ the King, MMG, Tagum Global, United Doctors, PTSI, Tagum City Jail, DavNor Provincial Jail",
                "categoryTag": "CITY OF TAGUM",
                "video": "../assets/videos/tagum_city.mp4"
            },
            {
                "id": 17,
                "type": "awardee",
                "title": "DR. ALFREDO A. LACERONA",
                "number": 17,
                "category": "WELCOME REMARKS",
                "subtitle": "Provincial Health Officer II",
                "categoryTag": "WELCOME ADDRESS"
            },
            {
                "id": 18,
                "type": "awardee",
                "title": "HON. EDWIN I. JUBAHIB, MMPA",
                "singleLine": True,
                "number": 18,
                "category": "INSPIRATIONAL MESSAGE",
                "subtitle": "Provincial Governor",
                "categoryTag": "PROVINCIAL LEADERSHIP"
            },
            {
                "id": 19,
                "type": "awardee",
                "title": "HON. CLARICE T. JUBAHIB",
                "singleLine": True,
                "number": 19,
                "category": "INSPIRATIONAL MESSAGE",
                "subtitle": "Provincial Vice-Governor",
                "categoryTag": "PROVINCIAL LEADERSHIP"
            },
            {
                "id": 20,
                "type": "awardee",
                "title": "DR. JOSEPHINE THERESE P. PARREÑAS",
                "singleLine": True,
                "number": 20,
                "category": "RATIONALE OF THE SUMMIT",
                "subtitle": "Provincial Health Officer I",
                "categoryTag": "RATIONALE"
            },
            {
                "id": 21,
                "type": "awardee",
                "title": "HON. LOU C. SUAYBAGUIO, REE, RN",
                "singleLine": True,
                "number": 21,
                "category": "MESSAGE OF SUPPORT",
                "subtitle": "Board Member District 1\nChairperson – Committee on Health",
                "categoryTag": "MESSAGE OF SUPPORT"
            },
            {
                "id": 22,
                "type": "awardee",
                "title": "PHOENIXES DANCE CREW",
                "number": 22,
                "category": "INTERMISSION NUMBER",
                "categoryTag": "INTERMISSION NUMBER"
            },
            {
                "id": 23,
                "type": "awardee",
                "title": "DIR. ELLENIETA HMV N. GAMOLO, MD, MPH, CESO IV",
                "singleLine": True,
                "number": 23,
                "category": "KEYNOTE MESSAGE",
                "subtitle": "OIC-Regional Director\nDOH Davao Center for Health Development (DCHD XI)",
                "representedBy": "Represented by Vergel Jay T. Bautista, MD, MPM\nProvincial Health Team Leader",
                "categoryTag": "KEYNOTE SPEAKER"
            },
            {
                "id": 24,
                "type": "awardee",
                "title": "COMMITMENT TOWARDS A\nTB-FREE DAVAO DEL NORTE",
                "number": 24,
                "category": "COMMITMENT CEREMONY",
                "subtitle": "Glomerlina A. Laag, RN\nProvincial NTP Nurse Coordinator",
                "categoryTag": "CALL TO ACTION"
            },
            {
                "id": 25,
                "type": "pledge",
                "title": "PLEDGE OF COMMITMENT",
                "number": 25,
                "category": "CEREMONIAL SIGNING & RECITATION",
                "subtitle": "Towards a TB-Free Davao del Norte and a TB-Free Philippines",
                "categoryTag": "ONE PROVINCE. ONE MISSION. ONE COMMITMENT: END TB.",
                "paragraphs": [
                    "ONE PROVINCE. ONE MISSION. ONE COMMITMENT: END TB.",
                    "We stand together today with a shared hope, a shared responsibility, and a shared commitment to build a TB-Free Davao del Norte and, ultimately, a TB-Free Philippines.",
                    "We recognize that behind every TB case is a person, a family, and a story. TB is more than a disease—it can bring fear, worry, financial hardship, and stigma. Yet we believe that TB can be prevented, treated, and cured, and that no one should have to face it alone.",
                    "With compassion and determination, we pledge to do our part in preventing TB, finding people who need care, supporting patients throughout their treatment, and protecting their families and communities.",
                    "We pledge to listen without judgment, to care with dignity, and to speak with kindness. We will help break the stigma surrounding TB and create communities where people feel safe to seek help, receive treatment, and complete their journey toward healing.",
                    "We recognize that ending TB is not the responsibility of one person, one office, or one sector. It is a shared commitment that calls for all of us—health workers, government, communities, private sector, civil society, development partners, and every individual—to work together and ensure that no one is left behind.",
                    "Today, we give not only our signatures, but also our word, our hearts, and our commitment to continue this work. We will stand with those affected by TB, support those who provide care, and do our part to ensure that every person has the opportunity to live a healthy and dignified life.",
                    "We commit ourselves to turning our words into action, our concern into compassion, and our commitment into lasting change.",
                    "For every person we find. For every patient we support. For every family we protect. For every community we empower. For a TB-Free Davao del Norte. For a TB-Free Philippines.",
                    "With one heart, one purpose, and one commitment, we pledge ourselves to the journey toward ending TB.",
                    "ONE PROVINCE. ONE MISSION. ONE COMMITMENT: END TB.",
                    "TOGETHER, WE CAN.",
                    "SO HELP US GOD."
                ]
            },
            {
                "id": 26,
                "type": "awardee",
                "title": "HEAD TURNER OF THE NIGHT",
                "number": 26,
                "category": "STYLE SPOTLIGHT AWARDS",
                "largeTitle": True,
                "categoryTag": "STYLE SPOTLIGHT"
            },
            {
                "id": 27,
                "type": "awardee",
                "title": "RED CARPET ROYALTY OF THE NIGHT",
                "number": 27,
                "category": "STYLE SPOTLIGHT AWARDS",
                "largeTitle": True,
                "categoryTag": "STYLE SPOTLIGHT"
            },
            {
                "id": 28,
                "type": "awardee",
                "title": "STAR OF THE NIGHT",
                "number": 28,
                "category": "STYLE SPOTLIGHT AWARDS",
                "largeTitle": True,
                "categoryTag": "STYLE SPOTLIGHT"
            },
            {
                "id": 29,
                "type": "awardee",
                "title": "RUBY D. ROSAL, RMT",
                "number": 29,
                "category": "CLOSING REMARKS",
                "subtitle": "Medical Technologist II\nProvincial NTP Med Tech Coordinator",
                "categoryTag": "CLOSING REMARKS"
            },
            {
                "id": 30,
                "type": "awardee",
                "title": "OFFICIAL CLOSING PHOTO OPPORTUNITY",
                "number": 30,
                "category": "PHOTO OPPORTUNITY",
                "subtitle": "Davao del Norte END TB Summit 2026\nAll Delegates and Partners",
                "categoryTag": "COMMEMORATIVE PHOTO"
            },
            {
                "id": 31,
                "type": "closing",
                "title": "TOGETHER, WE CAN END TB!",
                "subtitle": "ONE PROVINCE. ONE MISSION. ONE COMMITMENT: END TB."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # DECK 01: Special Awards (Partners, Consultants, DMOs, Provincial Offices)
    # -------------------------------------------------------------------------
    {
        "folder": "01-special-awards",
        "key": "tb-01-special-awards",
        "title": "Special Awards",
        "category": "SPECIAL AWARDS",
        "subTitle": "Honoring our partners, consultants, and champions in the fight to end Tuberculosis in Davao del Norte",
        "slides": [
            {
                "id": 0,
                "type": "title",
                "event": "DAVNOR TB SUMMIT 2026",
                "subEvent": "",
                "title": "RECOGNITION OF SPECIAL AWARDS",
                "category": "DAVNOR TB SUMMIT 2026",
                "citation": "Honoring our partners, consultants, and champions in the fight to end Tuberculosis in Davao del Norte"
            },
            {
                "id": 1,
                "type": "awardee",
                "title": "DEPARTMENT OF HEALTH –\nDAVAO CENTER FOR HEALTH DEVELOPMENT",
                "number": 1,
                "category": "SPECIAL AWARD",
                "categoryTag": "SPECIAL AWARD",
                "notes": "Regional Director Ellenieta HMV Gamolo — If the Reg'l. Director is not present, Ms. Evelyn U. Gelito will receive the award."
            },
            {
                "id": 2,
                "type": "awardee",
                "title": "HANSEL V. AMOGUIS, MD, MPM",
                "singleLine": True,
                "number": 2,
                "category": "SPECIAL AWARD",
                "subtitle": "Head - Infectious Cluster\nDOH-DCHD XI",
                "categoryTag": "SPECIAL AWARD",
                "notes": "Note: Cannot attend the event (per Emcee Program Guide)."
            },
            {
                "id": 3,
                "type": "awardee",
                "title": "EVELYN UY-GELITO, RN, MPH",
                "singleLine": True,
                "number": 3,
                "category": "SPECIAL AWARD",
                "subtitle": "NTP Program Manager\nDOH-DCHD XI",
                "categoryTag": "SPECIAL AWARD"
            },
            {
                "id": 4,
                "type": "awardee",
                "title": "JORDAN V. KINTANAR, RMT",
                "singleLine": True,
                "number": 4,
                "category": "SPECIAL AWARD",
                "subtitle": "NTP Med Tech Coordinator\nDOH-DCHD XI",
                "categoryTag": "SPECIAL AWARD"
            },
            {
                "id": 5,
                "type": "awardee",
                "title": "PHILIPPINE BUSINESS FOR SOCIAL PROGRESS (PBSP) ACCESS PROJECT",
                "number": 5,
                "category": "SPECIAL AWARD",
                "subtitle": "Project Team",
                "citations": [
                    "VIVIAN S. ANTONIO — Program Officer",
                    "PRINCESS SALCEDO-CORIAS, RN — TB Technical Officer",
                    "ELAINE GRACE N. ALIMES, RN — Regional Project Officer",
                    "JOBELLE L. FRANCO, RN — Program Officer",
                    "ELLEN G. GERMAN, RN — PMDT Nurse DRMC",
                    "KEZIA P. CABRERA, RMT — GenXpert Technician DRMC"
                ],
                "categoryTag": "SPECIAL AWARD"
            },
            {
                "id": 6,
                "type": "awardee",
                "title": "HON. LOU C. SUAYBAGUIO, REE, RN",
                "singleLine": True,
                "number": 6,
                "category": "SPECIAL AWARD",
                "subtitle": "Board Member District I\nChairperson - Committee on Health",
                "categoryTag": "SPECIAL AWARD"
            },
            {
                "id": 7,
                "type": "awardee",
                "title": "GLENN A. PONO, MD, FPCP, FPCCP",
                "singleLine": True,
                "number": 7,
                "category": "SPECIAL AWARD",
                "subtitle": "Internal Medicine / Pulmonologist\nDavao del Norte TB Consultant",
                "categoryTag": "SPECIAL AWARD"
            },
            {
                "id": 8,
                "type": "awardee",
                "title": "JANICE G. ESPARAGOZA, MD, FPCR, FUSP",
                "singleLine": True,
                "number": 8,
                "category": "SPECIAL AWARD",
                "subtitle": "Radiologist\nDavao del Norte TB Consultant",
                "categoryTag": "SPECIAL AWARD"
            },
            {
                "id": 9,
                "type": "awardee",
                "title": "MARIA VICTORIA L. LEGASPI, MD, FPCP, FPCCP, FCCP",
                "singleLine": True,
                "number": 9,
                "category": "SPECIAL AWARD",
                "subtitle": "Internal Medicine / Pulmonologist\nDavao del Norte TB Consultant",
                "categoryTag": "SPECIAL AWARD"
            },
            {
                "id": 10,
                "type": "awardee",
                "title": "JEORGIE ARVIN S. LEGASPI, DPCOM, FPSMS, MAHA",
                "singleLine": True,
                "number": 10,
                "category": "SPECIAL AWARD",
                "subtitle": "Internal Medicine / Occupational Medicine\nDavao del Norte TB Consultant",
                "categoryTag": "SPECIAL AWARD"
            },
            {
                "id": 11,
                "type": "awardee",
                "title": "JOEBELLE MAY GALANG-DELA CRUZ, MD, MPM, FPAFP",
                "singleLine": True,
                "number": 11,
                "category": "SPECIAL AWARD",
                "subtitle": "Vice Chairperson\nDavao del Norte TB Medical Advisory Committee\nDRMC",
                "categoryTag": "SPECIAL AWARD"
            },
            {
                "id": 12,
                "type": "awardee",
                "title": "VIKKI DARL R. RODRIGUEZ, MD, FPCP, DPSMID",
                "singleLine": True,
                "number": 12,
                "category": "SPECIAL AWARD",
                "subtitle": "Member\nDavao del Norte TB Medical Advisory Committee\nDRMC",
                "categoryTag": "SPECIAL AWARD"
            },
            {
                "id": 13,
                "type": "awardee",
                "title": "LOUELYN H. EXALA, MD, DBCOM",
                "singleLine": True,
                "number": 13,
                "category": "SPECIAL AWARD",
                "subtitle": "Member\nDavao del Norte TB Medical Advisory Committee\nRHU Kapalong",
                "categoryTag": "SPECIAL AWARD"
            },
            {
                "id": 14,
                "type": "awardee",
                "title": "DEVELOPMENT MANAGEMENT OFFICERS (DMOS)",
                "singleLine": True,
                "number": 14,
                "category": "SPECIAL AWARD",
                "subtitle": "DOH Provincial Health Team\nProvince of Davao del Norte",
                "citations": [
                    "VERGEL JAY T. BAUTISTA, MD, MPM — DMO V / Provincial Health Team Leader",
                    "ENGR. LORENA M. ORILLA, MPA — Development Management Officer",
                    "JENNIFER D. HINGGO, MPA — Development Management Officer",
                    "IAN PATRICK M. VIDAL, RMT — Development Management Officer",
                    "DARLENE DOROTHY C. ARAMASA, RMT — Development Management Officer"
                ],
                "categoryTag": "SPECIAL AWARD"
            },
            {
                "id": 15,
                "type": "awardee",
                "title": "PROVINCIAL SOCIAL WELFARE\nDEVELOPMENT OFFICE",
                "firstLineNoWrap": True,
                "number": 15,
                "category": "SPECIAL AWARD",
                "subtitle": "ROSALINDA O. RAPISTA, RSW, MPA\nP. G. Dept. Head",
                "categoryTag": "SPECIAL AWARD"
            },
            {
                "id": 16,
                "type": "awardee",
                "title": "PROVINCIAL ECONOMIC ENTERPRISE\nDEVELOPMENT OFFICE",
                "firstLineNoWrap": True,
                "number": 16,
                "category": "SPECIAL AWARD",
                "subtitle": "DOMINIC R. BASALO, MD, MPM\nP. G. Dept. Head",
                "categoryTag": "SPECIAL AWARD"
            },
            {
                "id": 17,
                "type": "closing",
                "title": "CONGRATULATIONS TO ALL SPECIAL AWARDEES",
                "subtitle": "DAVNOR TB SUMMIT 2026",
                "citation": "In grateful recognition of your invaluable dedication, technical assistance, and leadership in the elimination of Tuberculosis."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # DECK 02: Referring Facilities (18 Hospitals + 5 Jails)
    # -------------------------------------------------------------------------
    {
        "folder": "02-referring-facilities",
        "key": "tb-02-referring-facilities",
        "title": "Special Awards — Referring Facilities",
        "category": "REFERRING FACILITIES",
        "subTitle": "Honoring referring hospitals, medical clinics, and detention facilities supporting the TB diagnostic network",
        "slides": [
            {
                "id": 0,
                "type": "title",
                "event": "DAVNOR TB SUMMIT 2026",
                "subEvent": "",
                "title": "SPECIAL AWARDS\nREFERRING FACILITIES",
                "category": "DAVNOR TB SUMMIT 2026",
                "citation": "Recognizing dedicated hospitals, private medical centers, and detention facilities in presumptive TB identification and referral"
            },
            {
                "id": 1,
                "type": "awardee",
                "title": "DAVAO DEL NORTE HOSPITAL — CARMEN ZONE",
                "number": 1,
                "category": "REFERRING HOSPITAL",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 2,
                "type": "awardee",
                "title": "DAVAO DEL NORTE HOSPITAL — KAPALONG ZONE",
                "number": 2,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Kapalong, Davao del Norte",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 3,
                "type": "awardee",
                "title": "DRMC WARD EXTENSION (INFIRMARY)",
                "number": 3,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Sawata, Davao del Norte",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 4,
                "type": "awardee",
                "title": "JA ALEGRE MEDICAL CLINIC AND HOSPITAL",
                "number": 4,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Kapalong, Davao del Norte",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 5,
                "type": "awardee",
                "title": "CARMEN MEDICAL CLINIC AND HOSPITAL",
                "number": 5,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Carmen, Davao del Norte",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 6,
                "type": "awardee",
                "title": "BUNGABONG-SANICO MEDICAL CLINIC & MATERNITY HOSPITAL",
                "number": 6,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Sto. Tomas, Davao del Norte",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 7,
                "type": "awardee",
                "title": "ESTELA MEDICAL CLINIC & PHARMACY",
                "number": 7,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Sto. Tomas, Davao del Norte",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 8,
                "type": "awardee",
                "title": "EMILIO B. RIVERA PRIMARY CARE CENTER, INC.",
                "number": 8,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Sto. Tomas, Davao del Norte",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 9,
                "type": "awardee",
                "title": "MATUTES MEDICAL CLINIC AND HOSPITAL",
                "number": 9,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Sto. Tomas, Davao del Norte",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 10,
                "type": "awardee",
                "title": "METROPOLITAN POLYMEDICA COMMUNITY AND HOSPITAL, INC.",
                "number": 10,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Sto. Tomas, Davao del Norte",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 11,
                "type": "awardee",
                "title": "CAINGLET MEDICAL HOSPITAL, INC.",
                "number": 11,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Panabo City",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 12,
                "type": "awardee",
                "title": "GOOD SHEPHERD HOSPITAL OF PANABO CITY, INC.",
                "number": 12,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Panabo City",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 13,
                "type": "awardee",
                "title": "TADECO HOSPITAL",
                "number": 13,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Panabo City",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 14,
                "type": "awardee",
                "title": "AQUINO MEDICAL SPECIALISTS HOSPITAL, INC.",
                "number": 14,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Tagum City",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 15,
                "type": "awardee",
                "title": "CHRIST THE KING SPECIALISTS HOSPITAL",
                "number": 15,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Tagum City",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 16,
                "type": "awardee",
                "title": "MEDICAL MISSION GROUP HOSPITAL AND SERVICES COOPERATIVE OF TAGUM",
                "number": 16,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Tagum City",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 17,
                "type": "awardee",
                "title": "TAGUM GLOBAL MEDICAL CENTER, INC.",
                "number": 17,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Tagum City",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 18,
                "type": "awardee",
                "title": "UNITED DOCTORS HOSPITAL OF TAGUM, INC.",
                "number": 18,
                "category": "REFERRING HOSPITAL",
                "subtitle": "Tagum City",
                "categoryTag": "REFERRING FACILITY"
            },
            {
                "id": 19,
                "type": "awardee",
                "title": "DAVAO DEL NORTE PROVINCIAL REHABILITATION CENTER",
                "number": 19,
                "category": "DETENTION FACILITY",
                "image": "../assets/photos/jail_davnor_prc.jpg",
                "categoryTag": "JAILS & CORRECTIONS"
            },
            {
                "id": 20,
                "type": "awardee",
                "title": "TAGUM CITY DISTRICT JAIL — MALE DORMITORY",
                "number": 20,
                "category": "DETENTION FACILITY",
                "image": "../assets/photos/jail_tagum.jpg",
                "categoryTag": "JAILS & CORRECTIONS"
            },
            {
                "id": 21,
                "type": "awardee",
                "title": "TAGUM CITY DISTRICT JAIL — FEMALE DORMITORY",
                "number": 21,
                "category": "DETENTION FACILITY",
                "image": "../assets/photos/jail_tagum.jpg",
                "categoryTag": "JAILS & CORRECTIONS"
            },
            {
                "id": 22,
                "type": "awardee",
                "title": "PANABO CITY DISTRICT JAIL",
                "number": 22,
                "category": "DETENTION FACILITY",
                "image": "../assets/photos/jail_panabo.jpg",
                "categoryTag": "JAILS & CORRECTIONS"
            },
            {
                "id": 23,
                "type": "awardee",
                "title": "SAMAL CITY JAIL",
                "number": 23,
                "category": "DETENTION FACILITY",
                "image": "../assets/photos/jail_samal.jpg",
                "categoryTag": "JAILS & CORRECTIONS"
            },
            {
                "id": 24,
                "type": "awardee",
                "title": "SHARIFF AMILOARI S. MANIBPEL, MD, FPCP",
                "number": 24,
                "category": "TB MANDATORY NOTIFICATION",
                "subtitle": "Internal Medicine / Pulmonologist · Tagum City",
                "categoryTag": "TB MANDATORY NOTIFICATION"
            },
            {
                "id": 25,
                "type": "awardee",
                "title": "ERLYN D. LOPEZ, MD, FPCR, FPCCP",
                "number": 25,
                "category": "TB MANDATORY NOTIFICATION",
                "subtitle": "Pulmonologist · Panabo City",
                "categoryTag": "TB MANDATORY NOTIFICATION"
            },
            {
                "id": 26,
                "type": "closing",
                "title": "SALUTE TO ALL REFERRING HOSPITALS & DETENTION FACILITIES",
                "subtitle": "DAVNOR TB SUMMIT 2026",
                "citation": "In grateful recognition of your vital role in screening, early detection, and timely referral of presumptive TB patients."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # DECK 03: Individual Awards (TB Health Workforce)
    # -------------------------------------------------------------------------
    {
        "folder": "03-individual-awards",
        "key": "tb-03-individual-awards",
        "title": "Special Awards — TB Health Workforce",
        "category": "TB HEALTH WORKFORCE",
        "subTitle": "Honoring our frontline volunteers, specimen transport riders, coordinators, and diagnostic heroes",
        "slides": [
            {
                "id": 0,
                "type": "title",
                "event": "DAVNOR TB SUMMIT 2026",
                "subEvent": "Province of Davao del Norte · Provincial Health Office",
                "title": "SPECIAL AWARDS\nTB HEALTH WORKFORCE",
                "category": "DAVNOR TB SUMMIT 2026",
                "citation": "Honoring the dedication, courage, and frontline service of our community volunteers, riders, and laboratory personnel"
            },
            {
                "id": 1,
                "type": "section",
                "title": "TB COMMUNITY VOLUNTEERS",
                "noPanel": True,
                "categoryTag": "TB HEALTH WORKFORCE"
            },
            {
                "id": 2,
                "type": "awardee",
                "title": "MIGUELITA C. AQUINO",
                "number": 1,
                "category": "TB COMMUNITY VOLUNTEER",
                "subtitle": "Tagum City",
                "categoryTag": "COMMUNITY VOLUNTEER"
            },
            {
                "id": 3,
                "type": "awardee",
                "title": "EVELYN J. RAZONABLE",
                "number": 2,
                "category": "TB COMMUNITY VOLUNTEER",
                "subtitle": "Tagum City",
                "categoryTag": "COMMUNITY VOLUNTEER"
            },
            {
                "id": 4,
                "type": "awardee",
                "title": "MA. LUNA G. AMBITO",
                "number": 3,
                "category": "TB COMMUNITY VOLUNTEER",
                "subtitle": "Tagum City",
                "categoryTag": "COMMUNITY VOLUNTEER"
            },
            {
                "id": 5,
                "type": "awardee",
                "title": "EVELYN M. ECHALAS",
                "number": 4,
                "category": "TB COMMUNITY VOLUNTEER",
                "subtitle": "Asuncion",
                "categoryTag": "COMMUNITY VOLUNTEER"
            },
            {
                "id": 6,
                "type": "awardee",
                "title": "TITING D. PAYNAG",
                "number": 5,
                "category": "TB COMMUNITY VOLUNTEER",
                "subtitle": "Kapalong",
                "categoryTag": "COMMUNITY VOLUNTEER"
            },
            {
                "id": 7,
                "type": "section",
                "title": "SPECIMEN TRANSPORT RIDERS",
                "noPanel": True,
                "categoryTag": "TB HEALTH WORKFORCE"
            },
            {
                "id": 8,
                "type": "awardee",
                "title": "REYNALDO M. CELIS",
                "number": 6,
                "category": "SPECIMEN TRANSPORT RIDER",
                "subtitle": "Davao del Norte STRIDERS",
                "categoryTag": "STRIDERS"
            },
            {
                "id": 9,
                "type": "awardee",
                "title": "EDWIN S. SALANG",
                "number": 7,
                "category": "SPECIMEN TRANSPORT RIDER",
                "subtitle": "Davao del Norte STRIDERS",
                "categoryTag": "STRIDERS"
            },
            {
                "id": 10,
                "type": "awardee",
                "title": "GLADYS P. BANTILAN",
                "number": 8,
                "category": "SPECIMEN TRANSPORT RIDER",
                "subtitle": "Davao del Norte STRIDERS",
                "categoryTag": "STRIDERS"
            },
            {
                "id": 11,
                "type": "section",
                "title": "PSENOS ITIS PA & DRMC-PRTB NURSES",
                "noPanel": True,
                "categoryTag": "TB HEALTH WORKFORCE"
            },
            {
                "id": 12,
                "type": "awardee",
                "title": "JEANIZE YARI B. TURQUEZA",
                "number": 9,
                "category": "PRIVATE SECTOR ENGAGEMENT OFFICER",
                "categoryTag": "PSENOS"
            },
            {
                "id": 13,
                "type": "awardee",
                "title": "ALTHEA A. GONZALES, RMT",
                "number": 10,
                "category": "PRIVATE SECTOR ENGAGEMENT OFFICER",
                "categoryTag": "PSENOS"
            },
            {
                "id": 14,
                "type": "awardee",
                "title": "KRISTINE MARIE E. PANSOY",
                "number": 11,
                "category": "ITIS PROJECT ASSOCIATE",
                "subtitle": "Information Technology & Digital Systems Coordinator",
                "categoryTag": "ITIS ASSOCIATE"
            },
            {
                "id": 15,
                "type": "awardee",
                "title": "MANASIS M. DIAMANTE, RN",
                "number": 12,
                "category": "DRMC DR-TB NURSE",
                "subtitle": "Davao Regional Medical Center",
                "categoryTag": "DR-TB NURSE"
            },
            {
                "id": 16,
                "type": "awardee",
                "title": "ELLEN G. GERMAN, RN",
                "number": 13,
                "category": "DRMC DR-TB NURSE",
                "subtitle": "Davao Regional Medical Center",
                "categoryTag": "DR-TB NURSE"
            },
            {
                "id": 17,
                "type": "section",
                "title": "GENEXPERT TECHNICIANS",
                "noPanel": True,
                "categoryTag": "TB HEALTH WORKFORCE"
            },
            {
                "id": 18,
                "type": "awardee",
                "title": "JENRY KEN VINCENT I. MIBATO, RMT, MSMT, MLS(ASCPI)cm",
                "number": 14,
                "category": "GENEXPERT TECHNICIAN",
                "categoryTag": "GENEXPERT TECH"
            },
            {
                "id": 19,
                "type": "awardee",
                "title": "CRISTINA TIARA A. FERNANDEZ, RMT",
                "number": 15,
                "category": "GENEXPERT TECHNICIAN",
                "categoryTag": "GENEXPERT TECH"
            },
            {
                "id": 20,
                "type": "awardee",
                "title": "LEONA S. OLILA, RMT",
                "number": 16,
                "category": "GENEXPERT TECHNICIAN",
                "categoryTag": "GENEXPERT TECH"
            },
            {
                "id": 21,
                "type": "awardee",
                "title": "NADINE GEMMA S. EUSTAQUIO, RMT",
                "number": 17,
                "category": "GENEXPERT TECHNICIAN",
                "categoryTag": "GENEXPERT TECH"
            },
            {
                "id": 22,
                "type": "awardee",
                "title": "ALLEN GLENN B. SORIANO, RMT",
                "number": 18,
                "category": "GENEXPERT TECHNICIAN",
                "categoryTag": "GENEXPERT TECH"
            },
            {
                "id": 23,
                "type": "awardee",
                "title": "CHRISTINE DENNISE P. OLAYAN, RMT",
                "number": 19,
                "category": "GENEXPERT TECHNICIAN",
                "categoryTag": "GENEXPERT TECH"
            },
            {
                "id": 24,
                "type": "awardee",
                "title": "SHARON ROSE B. LACORDA, RMT",
                "number": 20,
                "category": "GENEXPERT TECHNICIAN",
                "categoryTag": "GENEXPERT TECH"
            },
            {
                "id": 25,
                "type": "awardee",
                "title": "ANNALOU O. OLANDRIA, RMT",
                "number": 21,
                "category": "GENEXPERT TECHNICIAN",
                "categoryTag": "GENEXPERT TECH"
            },
            {
                "id": 26,
                "type": "awardee",
                "title": "JENNIFER R. BRECIO, RMT",
                "number": 22,
                "category": "GENEXPERT TECHNICIAN",
                "categoryTag": "GENEXPERT TECH"
            },
            {
                "id": 27,
                "type": "closing",
                "title": "SALUTE TO THE DEDICATED DAVAO DEL NORTE TB WORKFORCE",
                "subtitle": "DAVNOR TB SUMMIT 2026",
                "citation": "In grateful recognition of your tireless dedication and essential service in specimen collection, rapid molecular testing, and frontline community care."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # DECK 04: TB Providing Facilities (DOTS Providing Non-Health Centers)
    # -------------------------------------------------------------------------
    {
        "folder": "04-tb-providers",
        "key": "tb-04-tb-providers",
        "title": "Recognition Awards to TB Providing Facilities",
        "category": "DOTS PROVIDING NON-HEALTH CENTER FACILITIES",
        "subTitle": "Honoring DOTS & IDOTS facilities delivering comprehensive TB diagnostic and patient-centered treatment",
        "slides": [
            {
                "id": 0,
                "type": "title",
                "event": "DAVNOR TB SUMMIT 2026",
                "subEvent": "Province of Davao del Norte · Provincial Health Office",
                "title": "RECOGNITION AWARDS TO TB PROVIDING FACILITIES",
                "category": "DAVNOR TB SUMMIT 2026",
                "citation": "Commending institutional DOTS & IDOTS partners for unwavering commitment in providing high-standard TB diagnosis and treatment"
            },
            {
                "id": 1,
                "type": "awardee",
                "title": "DAVAO REGIONAL MEDICAL CENTER",
                "singleLine": True,
                "number": 1,
                "category": "DOTS PROVIDING FACILITY",
                "categoryTag": "TB PROVIDING FACILITY"
            },
            {
                "id": 2,
                "type": "awardee",
                "title": "DAVAO REGIONAL MEDICAL CENTER — IDOTS",
                "singleLine": True,
                "number": 2,
                "category": "DOTS PROVIDING FACILITY",
                "categoryTag": "TB PROVIDING FACILITY"
            },
            {
                "id": 3,
                "type": "awardee",
                "title": "DAVAO DEL NORTE HOSPITAL — SAMAL ZONE",
                "number": 3,
                "category": "DOTS PROVIDING FACILITY",
                "categoryTag": "TB PROVIDING FACILITY"
            },
            {
                "id": 4,
                "type": "awardee",
                "title": "DAVAO PRISON AND PENAL FARM INFIRMARY",
                "number": 4,
                "category": "DOTS PROVIDING FACILITY",
                "image": "../assets/photos/jail_dapecol.jpg",
                "categoryTag": "TB PROVIDING FACILITY"
            },
            {
                "id": 5,
                "type": "awardee",
                "title": "PHILIPPINE TUBERCULOSIS SOCIETY, INC. — TAGUM",
                "biggerName": True,
                "number": 5,
                "category": "DOTS PROVIDING FACILITY",
                "image": "../assets/photos/ptsi_tagum.jpg",
                "categoryTag": "TB PROVIDING FACILITY"
            },
            {
                "id": 6,
                "type": "awardee",
                "title": "TAGUM DOCTORS HOSPITAL, INC.",
                "number": 6,
                "category": "DOTS PROVIDING FACILITY",
                "categoryTag": "TB PROVIDING FACILITY"
            },
            {
                "id": 7,
                "type": "awardee",
                "title": "TAGUM MEDICAL CITY",
                "number": 7,
                "category": "DOTS PROVIDING FACILITY",
                "categoryTag": "TB PROVIDING FACILITY"
            },
            {
                "id": 8,
                "type": "awardee",
                "title": "RIVERA MEDICAL CENTER, INC.",
                "number": 8,
                "category": "DOTS PROVIDING FACILITY",
                "categoryTag": "TB PROVIDING FACILITY"
            },
            {
                "id": 9,
                "type": "awardee",
                "title": "PANABO POLYMEDIC HOSPITAL, INC.",
                "number": 9,
                "category": "DOTS PROVIDING FACILITY",
                "categoryTag": "TB PROVIDING FACILITY"
            },
            {
                "id": 10,
                "type": "closing",
                "title": "SALUTE TO OUR DEDICATED TB PROVIDING FACILITIES",
                "subtitle": "DAVNOR TB SUMMIT 2026",
                "citation": "In grateful recognition of your sustained excellence in providing quality DOTS services and advancing patient-centered tuberculosis care."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # DECK 05: Individual TB Indicator Awards (14 Indicators)
    # -------------------------------------------------------------------------
    {
        "folder": "05-top-health-centers",
        "key": "tb-05-top-health-centers",
        "title": "Individual TB Indicator Awards",
        "category": "INDIVIDUAL TB INDICATOR AWARDS",
        "subTitle": "Recognizing outstanding facilities for exceptional achievements across the TB Cascades of Care",
        "slides": [
            {
                "id": 0,
                "type": "title",
                "event": "DAVNOR TB SUMMIT 2026",
                "subEvent": "Province of Davao del Norte · Provincial Health Office",
                "title": "INDIVIDUAL TB INDICATOR AWARDS",
                "category": "DAVNOR TB SUMMIT 2026",
                "citation": "Honoring excellence in case notification, treatment coverage, cure rate, contact tracing, laboratory surveillance, and integrated TB care"
            },
            {
                "id": 1,
                "type": "awardee",
                "title": "PHILIPPINE TUBERCULOSIS SOCIETY, INC. — TAGUM BRANCH",
                "number": 1,
                "highlightAward": True,
                "noLogo": True,
                "category": "HIGHEST NUMBER OF ENROLLED TB CASES — ALL FORMS",
                "subtitle": "567 Cases Enrolled in 2025",
                "categoryTag": "INDICATOR AWARD 01"
            },
            {
                "id": 2,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF KAPALONG",
                "number": 2,
                "highlightAward": True,
                "noLogo": True,
                "category": "HIGHEST TB CASE NOTIFICATION RATE",
                "subtitle": "580 per 100,000 Population in 2025",
                "categoryTag": "INDICATOR AWARD 02"
            },
            {
                "id": 3,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF KAPALONG",
                "number": 3,
                "highlightAward": True,
                "noLogo": True,
                "category": "HIGHEST TB TREATMENT COVERAGE RATE",
                "subtitle": "90.28% in 2025",
                "categoryTag": "INDICATOR AWARD 03"
            },
            {
                "id": 4,
                "type": "awardee",
                "title": "CITY HEALTH OFFICE OF TAGUM",
                "number": 4,
                "highlightAward": True,
                "noLogo": True,
                "category": "HIGHEST NUMBER OF ENROLLED AND TREATED TB IN CHILDREN CASES",
                "subtitle": "45 Cases in 2025",
                "categoryTag": "INDICATOR AWARD 04"
            },
            {
                "id": 5,
                "type": "awardee",
                "title": "CITY HEALTH OFFICE OF PANABO",
                "number": 5,
                "highlightAward": True,
                "noLogo": True,
                "category": "HIGHEST NUMBER OF CURED DS-TB CASES",
                "subtitle": "242 Cases in 2025 (Cohort 2024)",
                "categoryTag": "INDICATOR AWARD 05"
            },
            {
                "id": 6,
                "type": "awardee",
                "title": "PHILIPPINE TUBERCULOSIS SOCIETY, INC. — TAGUM BRANCH",
                "number": 6,
                "highlightAward": True,
                "noLogo": True,
                "category": "HIGHEST NUMBER OF SUCCESSFULLY TREATED DS-TB CASES",
                "subtitle": "518 Successfully Treated Cases in 2025 (Cohort 2024)",
                "categoryTag": "INDICATOR AWARD 06"
            },
            {
                "id": 7,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF SAWATA",
                "number": 7,
                "highlightAward": True,
                "noLogo": True,
                "category": "HIGHEST DS-TB CURE RATE",
                "subtitle": "97% in 2025 (Cohort 2024)",
                "categoryTag": "INDICATOR AWARD 07"
            },
            {
                "id": 8,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF SAWATA",
                "number": 8,
                "highlightAward": True,
                "noLogo": True,
                "category": "HIGHEST DS-TB TREATMENT SUCCESS RATE",
                "subtitle": "100% in 2025 (Cohort 2024)",
                "categoryTag": "INDICATOR AWARD 08"
            },
            {
                "id": 9,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF CARMEN",
                "number": 9,
                "highlightAward": True,
                "noLogo": True,
                "category": "HIGHEST NUMBER OF CLOSE CONTACTS PROVIDED WITH TB PREVENTIVE TREATMENT",
                "subtitle": "255 Cases in 2025",
                "categoryTag": "INDICATOR AWARD 09"
            },
            {
                "id": 10,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF KAPALONG",
                "number": 10,
                "highlightAward": True,
                "noLogo": True,
                "category": "100% PICT COVERAGE RATE WITH THE HIGHEST NUMBER OF TB PATIENTS TESTED FOR HIV",
                "subtitle": "435 Cases in 2025",
                "categoryTag": "INDICATOR AWARD 10"
            },
            {
                "id": 11,
                "type": "awardee",
                "title": "PHILIPPINE TUBERCULOSIS SOCIETY, INC. — TAGUM BRANCH",
                "number": 11,
                "highlightAward": True,
                "noLogo": True,
                "category": "HIGHEST NUMBER OF ELIGIBLE TB PATIENTS TESTED FOR DIABETES",
                "subtitle": "555 Cases in 2025",
                "categoryTag": "INDICATOR AWARD 11"
            },
            {
                "id": 12,
                "type": "awardee",
                "title": "CITY HEALTH OFFICE OF PANABO",
                "number": 12,
                "highlightAward": True,
                "noLogo": True,
                "category": "HIGHEST NUMBER OF SPUTUM-SMEARED TESTED",
                "subtitle": "864 Cases in 2025",
                "categoryTag": "INDICATOR AWARD 12"
            },
            {
                "id": 13,
                "type": "awardee",
                "title": "CITY HEALTH OFFICE OF TAGUM",
                "number": 13,
                "highlightAward": True,
                "noLogo": True,
                "category": "TOP PERFORMING RAPID TB DIAGNOSTIC LABORATORY (RTDL) IN DAVAO DEL NORTE",
                "subtitle": "3,369 Presumptive TB Patients Tested in 2025",
                "categoryTag": "INDICATOR AWARD 13"
            },
            {
                "id": 14,
                "type": "awardee",
                "title": "DAVAO REGIONAL MEDICAL CENTER",
                "singleLine": True,
                "number": 14,
                "highlightAward": True,
                "noLogo": True,
                "category": "SPECIAL COMMENDATION AWARD\nOUTSTANDING RAPID TB DIAGNOSTIC LABORATORY (RTDL) SERVICE AWARD",
                "categoryTag": "SPECIAL COMMENDATION"
            },
            {
                "id": 15,
                "type": "closing",
                "title": "CONGRATULATIONS TO ALL TOP PERFORMING HEALTH CENTERS",
                "subtitle": "DAVNOR TB SUMMIT 2026",
                "citation": "Recognizing leadership, diligence, and data-driven healthcare achievements transforming the fight against tuberculosis in Davao del Norte."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # DECK 06: Top Performing BHW (Rank 10–4)
    # -------------------------------------------------------------------------
    {
        "folder": "06-top-bhw-10-4",
        "key": "tb-06-top-bhw-10-4",
        "title": "Top Performing BHW (Rank 10–4)",
        "category": "TOP 10 BARANGAY HEALTH WORKERS",
        "subTitle": "Distinction Awards for Outstanding Dedication in TB Case Finding, Patient Support, and Community Education",
        "slides": [
            {
                "id": 0,
                "type": "title",
                "event": "DAVNOR TB SUMMIT 2026",
                "subEvent": "Province of Davao del Norte · Provincial Health Office",
                "title": "TOP PERFORMING BARANGAY HEALTH WORKERS",
                "category": "DISTINCTION AWARDS",
                "citation": "In grateful recognition of your commendable performance and valuable contribution to the implementation of the TB Prevention and Control Program"
            },
            {
                "id": 1,
                "type": "awardee",
                "title": "MELROSE S. MEDIDA",
                "number": 1,
                "category": "RANK 10 · DISTINCTION AWARD",
                "subtitle": "Barangay Macgum\nMunicipality of New Corella",
                "categoryTag": "10TH PLACE"
            },
            {
                "id": 2,
                "type": "awardee",
                "title": "JENNIFE C. ROVIRA",
                "number": 2,
                "category": "RANK 9 · DISTINCTION AWARD",
                "subtitle": "Barangay San Jose\nMunicipality of Sto. Tomas",
                "categoryTag": "9TH PLACE"
            },
            {
                "id": 3,
                "type": "awardee",
                "title": "MARY JANE B. CARGO",
                "number": 3,
                "category": "RANK 8 · DISTINCTION AWARD",
                "subtitle": "Barangay New Casay\nMunicipality of Braulio E. Dujali",
                "categoryTag": "8TH PLACE"
            },
            {
                "id": 4,
                "type": "awardee",
                "title": "LORENA G. RUZ",
                "number": 4,
                "category": "RANK 7 · DISTINCTION AWARD",
                "subtitle": "Barangay New Visayas\nCity of Panabo",
                "categoryTag": "7TH PLACE"
            },
            {
                "id": 5,
                "type": "awardee",
                "title": "HELEN B. FERNANDEZ",
                "number": 5,
                "category": "RANK 6 · DISTINCTION AWARD",
                "subtitle": "Barangay Mamangan\nMunicipality of Sawata",
                "categoryTag": "6TH PLACE"
            },
            {
                "id": 6,
                "type": "awardee",
                "title": "ESABETH SAMPAG",
                "number": 6,
                "category": "RANK 5 · DISTINCTION AWARD",
                "subtitle": "Barangay Gupitan\nMunicipality of Kapalong",
                "categoryTag": "5TH PLACE"
            },
            {
                "id": 7,
                "type": "awardee",
                "title": "AZENITH M. PAYBANO",
                "number": 7,
                "category": "RANK 4 · DISTINCTION AWARD",
                "subtitle": "Barangay San Miguel\nCity of Tagum",
                "categoryTag": "4TH PLACE"
            },
            {
                "id": 8,
                "type": "closing",
                "title": "MABUHAY ANG ATING MGA BARANGAY HEALTH WORKERS!",
                "subtitle": "DAVNOR TB SUMMIT 2026",
                "citation": "Salute to our frontline heroes bridging communities and healthcare facilities in the shared mission to eliminate tuberculosis."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # DECK 07: Top Performing Barangay (Rank 10–4)
    # -------------------------------------------------------------------------
    {
        "folder": "07-top-barangay-10-4",
        "key": "tb-07-top-barangay-10-4",
        "title": "Top Performing Barangay (Rank 10–4)",
        "category": "TOP 10 BARANGAY HEALTH STATIONS",
        "subTitle": "Distinction Awards for Strengthening the Four TB Cascades of Care and Local Political Commitment",
        "slides": [
            {
                "id": 0,
                "type": "title",
                "event": "DAVNOR TB SUMMIT 2026",
                "subEvent": "Province of Davao del Norte · Provincial Health Office",
                "title": "TOP PERFORMING BARANGAY HEALTH STATIONS",
                "category": "DISTINCTION AWARDS",
                "citation": "Recognizing commendable performance in the Four TB Cascades of Care — Screening, Testing, Treatment, and Prevention — with strong local leadership"
            },
            {
                "id": 1,
                "type": "awardee",
                "title": "BHS - SINDATON",
                "titleSub": "PANABO CITY",
                "number": 1,
                "category": "RANK 10 · DISTINCTION AWARD",
                "subtitle": "Hon. Eduardo O. Bernaldez\nBarangay Captain",
                "categoryTag": "10TH PLACE"
            },
            {
                "id": 2,
                "type": "awardee",
                "title": "BHS - SAN MIGUEL",
                "titleSub": "TAGUM CITY",
                "number": 2,
                "category": "RANK 9 · DISTINCTION AWARD",
                "subtitle": "Hon. Maximo D. Suico\nBarangay Captain",
                "categoryTag": "9TH PLACE"
            },
            {
                "id": 3,
                "type": "awardee",
                "title": "BHS - CEBULANO",
                "titleSub": "CARMEN",
                "number": 3,
                "category": "RANK 8 · DISTINCTION AWARD",
                "subtitle": "Hon. Jerson R. Tacmoy\nBarangay Captain",
                "categoryTag": "8TH PLACE"
            },
            {
                "id": 4,
                "type": "awardee",
                "title": "BHS - MAMANGAN",
                "titleSub": "SAWATA",
                "number": 4,
                "category": "RANK 7 · DISTINCTION AWARD",
                "subtitle": "Hon. Joel F. Hernandez\nBarangay Captain",
                "categoryTag": "7TH PLACE"
            },
            {
                "id": 5,
                "type": "awardee",
                "title": "BHS - MAGDUM",
                "titleSub": "TAGUM CITY",
                "number": 5,
                "category": "RANK 6 · DISTINCTION AWARD",
                "subtitle": "Hon. Clarita B. Rey\nBarangay Captain",
                "categoryTag": "6TH PLACE"
            },
            {
                "id": 6,
                "type": "awardee",
                "title": "BHS - LIMBAAN",
                "titleSub": "NEW CORELLA",
                "number": 6,
                "category": "RANK 5 · DISTINCTION AWARD",
                "subtitle": "Hon. Orbestondo P. Palen\nBarangay Captain",
                "categoryTag": "5TH PLACE"
            },
            {
                "id": 7,
                "type": "awardee",
                "title": "BHS - PAG-ASA",
                "titleSub": "KAPALONG",
                "number": 7,
                "category": "RANK 4 · DISTINCTION AWARD",
                "subtitle": "Hon. Ricardo B. Maymay\nBarangay Captain",
                "categoryTag": "4TH PLACE"
            },
            {
                "id": 8,
                "type": "closing",
                "title": "CONGRATULATIONS TO OUR CHAMPION BARANGAYS",
                "subtitle": "DAVNOR TB SUMMIT 2026",
                "citation": "Salute to our exemplary barangay leadership and frontline health stations championing community tuberculosis prevention and care."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # DECK 08: Consolation TB Providers (Distinction Ranks 13–4)
    # -------------------------------------------------------------------------
    {
        "folder": "08-consolation-tb-providers",
        "key": "tb-08-consolation-tb-providers",
        "title": "Consolation Awards — TB Providing Facilities",
        "category": "TOP TB PROVIDING HEALTH CENTER FACILITIES",
        "subTitle": "Distinction Awards (Rank 13th to 4th) Commending Dedicated TB Service Delivery Across Davao del Norte",
        "slides": [
            {
                "id": 0,
                "type": "title",
                "event": "DAVNOR TB SUMMIT 2026",
                "subEvent": "",
                "title": "DISTINCTION AWARDS\nTB PROVIDING HEALTH CENTER FACILITIES",
                "category": "DAVNOR TB SUMMIT 2026",
                "citation": "In grateful recognition of commendable performance and dedicated service in the implementation of the Davao del Norte TB Prevention and Control Program"
            },
            {
                "id": 1,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF TALAINGOD",
                "number": 1,
                "highlightAward": True,
                "noLogo": True,
                "category": "DISTINCTION AWARD",
                "subtitle": "Overall Score: 29.48%",
                "categoryTag": "13TH PLACE"
            },
            {
                "id": 2,
                "type": "awardee",
                "title": "DISTRICT HEALTH OFFICE OF KAPUTIAN",
                "number": 2,
                "highlightAward": True,
                "noLogo": True,
                "category": "DISTINCTION AWARD",
                "subtitle": "Overall Score: 32.69%",
                "categoryTag": "12TH PLACE"
            },
            {
                "id": 3,
                "type": "awardee",
                "title": "DISTRICT HEALTH OFFICE OF BABAK",
                "number": 3,
                "highlightAward": True,
                "noLogo": True,
                "category": "DISTINCTION AWARD",
                "subtitle": "Overall Score: 34.77%",
                "categoryTag": "11TH PLACE"
            },
            {
                "id": 4,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF BRAULIO E. DUJALI",
                "number": 4,
                "highlightAward": True,
                "noLogo": True,
                "category": "DISTINCTION AWARD",
                "subtitle": "Overall Score: 37.96%",
                "categoryTag": "10TH PLACE"
            },
            {
                "id": 5,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF ASUNCION",
                "number": 5,
                "highlightAward": True,
                "noLogo": True,
                "category": "DISTINCTION AWARD",
                "subtitle": "Overall Score: 41.66%",
                "categoryTag": "9TH PLACE"
            },
            {
                "id": 6,
                "type": "awardee",
                "title": "DISTRICT HEALTH OFFICE OF SAMAL",
                "number": 6,
                "highlightAward": True,
                "noLogo": True,
                "category": "DISTINCTION AWARD",
                "subtitle": "Overall Score: 41.79%",
                "categoryTag": "8TH PLACE"
            },
            {
                "id": 7,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF NEW CORELLA",
                "number": 7,
                "highlightAward": True,
                "noLogo": True,
                "category": "DISTINCTION AWARD",
                "subtitle": "Overall Score: 47.74%",
                "categoryTag": "7TH PLACE"
            },
            {
                "id": 8,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF SAWATA",
                "number": 8,
                "highlightAward": True,
                "noLogo": True,
                "category": "DISTINCTION AWARD",
                "subtitle": "Overall Score: 50.43%",
                "categoryTag": "6TH PLACE"
            },
            {
                "id": 9,
                "type": "awardee",
                "title": "CITY HEALTH OFFICE OF PANABO",
                "number": 9,
                "highlightAward": True,
                "noLogo": True,
                "category": "DISTINCTION AWARD",
                "subtitle": "Overall Score: 57.33%",
                "categoryTag": "5TH PLACE"
            },
            {
                "id": 10,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF CARMEN",
                "number": 10,
                "highlightAward": True,
                "noLogo": True,
                "category": "DISTINCTION AWARD",
                "subtitle": "Overall Score: 60.92%",
                "categoryTag": "4TH PLACE"
            },
            {
                "id": 11,
                "type": "closing",
                "title": "SALUTE TO ALL TB PROVIDING\nHEALTH CENTER FACILITIES",
                "subtitle": "DAVNOR TB SUMMIT 2026",
                "citation": "Your steadfast dedication, community mobilization, and resilient healthcare delivery inspire the entire Province of Davao del Norte."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # DECK 09: Top Performing BHW (Rank 3–1 / Podium)
    # -------------------------------------------------------------------------
    {
        "folder": "09-top-bhw-3-1",
        "key": "tb-09-top-bhw-3-1",
        "title": "Top Performing BHW (Rank 3–1 / Podium)",
        "category": "OUTSTANDING BARANGAY HEALTH WORKERS",
        "subTitle": "Grand Podium Celebration of the Top 3, Top 2, and Champion Barangay Health Workers of Davao del Norte",
        "slides": [
            {
                "id": 0,
                "type": "title",
                "event": "DAVNOR TB SUMMIT 2026",
                "subEvent": "Province of Davao del Norte · Provincial Health Office",
                "title": "TOP 3 OUTSTANDING BARANGAY HEALTH WORKERS",
                "category": "DAVNOR TB SUMMIT 2026",
                "citation": "Celebrating the highest achievers in frontline TB case finding, community mobilization, and patient adherence across Davao del Norte"
            },
            {
                "id": 1,
                "type": "podium_showcase",
                "title": "TOP 3 OUTSTANDING BARANGAY HEALTH WORKERS",
                "category": "THE TOP 3 FINALISTS",
                "categoryTag": "TOP 3 FINALISTS",
                "contenders": [
                    {
                        "name": "EVELYN M. ECHALAS",
                        "subtitle": "Cambanogoy, Asuncion",
                        "image": "../assets/photos/bhw_top2_echalas.jpg"
                    },
                    {
                        "name": "MIGUELITA C. AQUINO",
                        "subtitle": "Madaum, Tagum City",
                        "image": "../assets/photos/bhw_top1_aquino.jpg"
                    },
                    {
                        "name": "LUZVIMINDA C. MELLEJOR",
                        "subtitle": "Ising, Carmen",
                        "image": "../assets/photos/bhw_top3_mellejor.jpg"
                    }
                ]
            },
            {
                "id": 2,
                "type": "podium_showcase",
                "title": "REVEALING TOP 3...",
                "category": "WHO IS OUR 3RD PLACE WINNER?",
                "categoryTag": "SHUFFLING TOP 3",
                "shuffle": True,
                "countdown": 5,
                "autoAdvance": True,
                "contenders": [
                    {
                        "name": "EVELYN M. ECHALAS",
                        "subtitle": "Cambanogoy, Asuncion",
                        "image": "../assets/photos/bhw_top2_echalas.jpg"
                    },
                    {
                        "name": "MIGUELITA C. AQUINO",
                        "subtitle": "Madaum, Tagum City",
                        "image": "../assets/photos/bhw_top1_aquino.jpg"
                    },
                    {
                        "name": "LUZVIMINDA C. MELLEJOR",
                        "subtitle": "Ising, Carmen",
                        "image": "../assets/photos/bhw_top3_mellejor.jpg"
                    }
                ]
            },
            {
                "id": 3,
                "type": "awardee",
                "title": "LUZVIMINDA C. MELLEJOR",
                "number": 3,
                "category": "TOP 3 OUTSTANDING BARANGAY HEALTH WORKER",
                "subtitle": "Barangay Ising · Municipality of Carmen · Overall Score: 75/100",
                "image": "../assets/photos/bhw_top3_mellejor.jpg",
                "autoConfetti": True,
                "categoryTag": "🥉 3RD PLACE"
            },
            {
                "id": 4,
                "type": "podium_showcase",
                "title": "TWO FINALISTS REMAINING",
                "category": "REVEALING TOP 2...",
                "categoryTag": "SHUFFLING TOP 2",
                "shuffle": True,
                "countdown": 5,
                "autoAdvance": True,
                "contenders": [
                    {
                        "name": "EVELYN M. ECHALAS",
                        "subtitle": "Cambanogoy, Asuncion",
                        "image": "../assets/photos/bhw_top2_echalas.jpg"
                    },
                    {
                        "name": "MIGUELITA C. AQUINO",
                        "subtitle": "Madaum, Tagum City",
                        "image": "../assets/photos/bhw_top1_aquino.jpg"
                    },
                    {
                        "name": "LUZVIMINDA C. MELLEJOR",
                        "subtitle": "Ising, Carmen",
                        "image": "../assets/photos/bhw_top3_mellejor.jpg",
                        "faded": True,
                        "justEliminated": True,
                        "rankLabel": "🥉 3RD PLACE"
                    }
                ]
            },
            {
                "id": 5,
                "type": "awardee",
                "title": "EVELYN M. ECHALAS",
                "number": 5,
                "category": "TOP 2 OUTSTANDING BARANGAY HEALTH WORKER",
                "subtitle": "Barangay Cambanogoy · Municipality of Asuncion · Overall Score: 76/100",
                "image": "../assets/photos/bhw_top2_echalas.jpg",
                "autoConfetti": True,
                "categoryTag": "🥈 2ND PLACE"
            },
            {
                "id": 6,
                "type": "podium_showcase",
                "title": "AND OUR GRAND CHAMPION IS...",
                "category": "FINAL REVEAL",
                "categoryTag": "CHAMPION REVEAL",
                "countdown": 5,
                "autoAdvance": True,
                "contenders": [
                    {
                        "name": "EVELYN M. ECHALAS",
                        "subtitle": "Cambanogoy, Asuncion",
                        "image": "../assets/photos/bhw_top2_echalas.jpg",
                        "faded": True,
                        "justEliminated": True,
                        "rankLabel": "🥈 2ND PLACE"
                    },
                    {
                        "name": "MIGUELITA C. AQUINO",
                        "subtitle": "Madaum, Tagum City",
                        "image": "../assets/photos/bhw_top1_aquino.jpg"
                    },
                    {
                        "name": "LUZVIMINDA C. MELLEJOR",
                        "subtitle": "Ising, Carmen",
                        "image": "../assets/photos/bhw_top3_mellejor.jpg",
                        "faded": True,
                        "rankLabel": "🥉 3RD PLACE"
                    }
                ]
            },
            {
                "id": 7,
                "type": "awardee",
                "title": "MIGUELITA C. AQUINO",
                "number": 7,
                "category": "TOP 1 OUTSTANDING BARANGAY HEALTH WORKER",
                "subtitle": "Barangay Madaum · City of Tagum · Overall Score: 78/100",
                "image": "../assets/photos/bhw_top1_aquino.jpg",
                "autoConfetti": "grand",
                "categoryTag": "🥇 GRAND CHAMPION"
            },
            {
                "id": 8,
                "type": "closing",
                "title": "CONGRATULATIONS TO OUR CHAMPION BARANGAY HEALTH WORKERS",
                "subtitle": "DAVNOR TB SUMMIT 2026",
                "citation": "In grateful recognition of your outstanding dedication, compassion, and exemplary service in achieving a TB-free Davao del Norte."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # DECK 10: Top Performing Barangay (Rank 3–1 / Podium)
    # -------------------------------------------------------------------------
    {
        "folder": "10-top-barangay-3-1",
        "key": "tb-10-top-barangay-3-1",
        "title": "Top Performing Barangay (Rank 3–1 / Podium)",
        "category": "OUTSTANDING BARANGAY HEALTH STATIONS",
        "subTitle": "Grand Podium Celebration of the Top 3, Top 2, and Champion Barangay Health Stations in TB Elimination",
        "slides": [
            {
                "id": 0,
                "type": "title",
                "event": "DAVNOR TB SUMMIT 2026",
                "subEvent": "Province of Davao del Norte · Provincial Health Office",
                "title": "TOP 3 OUTSTANDING BARANGAY HEALTH STATIONS",
                "category": "DAVNOR TB SUMMIT 2026",
                "citation": "Honoring excellence in the Four TB Cascades of Care — Screening, Testing, Treatment, and Prevention — with steadfast political leadership"
            },
            {
                "id": 1,
                "type": "podium_showcase",
                "title": "TOP 3 OUTSTANDING BARANGAY HEALTH STATIONS",
                "category": "THE TOP 3 FINALISTS",
                "categoryTag": "TOP 3 FINALISTS",
                "contenders": [
                    {
                        "name": "BHS — CAPUNGAGAN, KAPALONG",
                        "subtitle": "Hon. Sergio A. Acquiatan",
                        "image": "../assets/photos/bhs_top2_capungagan_kapalong.jpg"
                    },
                    {
                        "name": "BHS — GUPITAN, KAPALONG",
                        "subtitle": "Hon. Marco Antonio O. Pupa",
                        "image": "../assets/photos/bhs_top1_gupitan_kapalong.jpg"
                    },
                    {
                        "name": "BHS — MADAUM 1, TAGUM CITY",
                        "subtitle": "Hon. Leo C. Uy",
                        "image": "../assets/photos/bhs_top3_madaum_tagum.jpg"
                    }
                ]
            },
            {
                "id": 2,
                "type": "podium_showcase",
                "title": "REVEALING TOP 3...",
                "category": "WHO IS OUR 3RD PLACE WINNER?",
                "categoryTag": "SHUFFLING TOP 3",
                "shuffle": True,
                "countdown": 5,
                "autoAdvance": True,
                "contenders": [
                    {
                        "name": "BHS — CAPUNGAGAN, KAPALONG",
                        "subtitle": "Hon. Sergio A. Acquiatan",
                        "image": "../assets/photos/bhs_top2_capungagan_kapalong.jpg"
                    },
                    {
                        "name": "BHS — GUPITAN, KAPALONG",
                        "subtitle": "Hon. Marco Antonio O. Pupa",
                        "image": "../assets/photos/bhs_top1_gupitan_kapalong.jpg"
                    },
                    {
                        "name": "BHS — MADAUM 1, TAGUM CITY",
                        "subtitle": "Hon. Leo C. Uy",
                        "image": "../assets/photos/bhs_top3_madaum_tagum.jpg"
                    }
                ]
            },
            {
                "id": 3,
                "type": "awardee",
                "title": "BHS — MADAUM 1, TAGUM CITY",
                "number": 3,
                "category": "TOP 3 OUTSTANDING BARANGAY HEALTH STATION",
                "subtitle": "Punong Barangay: Hon. Leo C. Uy · Overall Score: 74/100",
                "image": "../assets/photos/bhs_top3_madaum_tagum.jpg",
                "autoConfetti": True,
                "categoryTag": "🥉 3RD PLACE"
            },
            {
                "id": 4,
                "type": "podium_showcase",
                "title": "TWO FINALISTS REMAINING",
                "category": "REVEALING TOP 2...",
                "categoryTag": "SHUFFLING TOP 2",
                "shuffle": True,
                "countdown": 5,
                "autoAdvance": True,
                "contenders": [
                    {
                        "name": "BHS — CAPUNGAGAN, KAPALONG",
                        "subtitle": "Hon. Sergio A. Acquiatan",
                        "image": "../assets/photos/bhs_top2_capungagan_kapalong.jpg"
                    },
                    {
                        "name": "BHS — GUPITAN, KAPALONG",
                        "subtitle": "Hon. Marco Antonio O. Pupa",
                        "image": "../assets/photos/bhs_top1_gupitan_kapalong.jpg"
                    },
                    {
                        "name": "BHS — MADAUM 1, TAGUM CITY",
                        "subtitle": "Hon. Leo C. Uy",
                        "image": "../assets/photos/bhs_top3_madaum_tagum.jpg",
                        "faded": True,
                        "justEliminated": True,
                        "rankLabel": "🥉 3RD PLACE"
                    }
                ]
            },
            {
                "id": 5,
                "type": "awardee",
                "title": "BHS — CAPUNGAGAN, KAPALONG",
                "number": 5,
                "category": "TOP 2 OUTSTANDING BARANGAY HEALTH STATION",
                "subtitle": "Punong Barangay: Hon. Sergio A. Acquiatan · Overall Score: 76/100",
                "image": "../assets/photos/bhs_top2_capungagan_kapalong.jpg",
                "autoConfetti": True,
                "categoryTag": "🥈 2ND PLACE"
            },
            {
                "id": 6,
                "type": "podium_showcase",
                "title": "AND OUR GRAND CHAMPION IS...",
                "category": "FINAL REVEAL",
                "categoryTag": "CHAMPION REVEAL",
                "countdown": 5,
                "autoAdvance": True,
                "contenders": [
                    {
                        "name": "BHS — CAPUNGAGAN, KAPALONG",
                        "subtitle": "Hon. Sergio A. Acquiatan",
                        "image": "../assets/photos/bhs_top2_capungagan_kapalong.jpg",
                        "faded": True,
                        "justEliminated": True,
                        "rankLabel": "🥈 2ND PLACE"
                    },
                    {
                        "name": "BHS — GUPITAN, KAPALONG",
                        "subtitle": "Hon. Marco Antonio O. Pupa",
                        "image": "../assets/photos/bhs_top1_gupitan_kapalong.jpg"
                    },
                    {
                        "name": "BHS — MADAUM 1, TAGUM CITY",
                        "subtitle": "Hon. Leo C. Uy",
                        "image": "../assets/photos/bhs_top3_madaum_tagum.jpg",
                        "faded": True,
                        "rankLabel": "🥉 3RD PLACE"
                    }
                ]
            },
            {
                "id": 7,
                "type": "awardee",
                "title": "BHS — GUPITAN, KAPALONG",
                "number": 7,
                "category": "TOP 1 OUTSTANDING BARANGAY HEALTH STATION",
                "subtitle": "Punong Barangay: Hon. Marco Antonio O. Pupa · Overall Score: 79/100",
                "image": "../assets/photos/bhs_top1_gupitan_kapalong.jpg",
                "autoConfetti": "grand",
                "categoryTag": "🥇 GRAND CHAMPION"
            },
            {
                "id": 8,
                "type": "closing",
                "title": "CONGRATULATIONS TO OUR CHAMPION BARANGAYS!",
                "subtitle": "DAVNOR TB SUMMIT 2026",
                "citation": "In recognition of your outstanding performance, strong political commitment, and exemplary partnership in achieving a TB-free Davao del Norte."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # DECK 11: Top TB Providers (Rank 3–1 / Podium)
    # -------------------------------------------------------------------------
    {
        "folder": "11-top-tb-providers-3-1",
        "key": "tb-11-top-tb-providers-3-1",
        "title": "Top Performing TB Providing Facilities (Rank 3–1 / Podium)",
        "category": "GRAND PODIUM AWARDEES",
        "subTitle": "Grand Podium Celebration of Bronze, Silver, and Champion TB Providing Facilities: Sto. Tomas, Tagum City, and Kapalong",
        "slides": [
            {
                "id": 0,
                "type": "title",
                "event": "DAVNOR TB SUMMIT 2026",
                "subEvent": "Province of Davao del Norte · Provincial Health Office",
                "title": "TOP 3 PERFORMING TB PROVIDING\nHEALTH CENTER FACILITIES",
                "category": "DAVNOR TB SUMMIT 2026",
                "citation": "Grand celebration of the Bronze, Silver, and Champion Municipal and City Health Offices leading the elimination of TB in Davao del Norte"
            },
            {
                "id": 1,
                "type": "podium_showcase",
                "title": "TOP 3 PERFORMING TB PROVIDING FACILITIES",
                "category": "THE TOP 3 FINALISTS",
                "categoryTag": "TOP 3 FINALISTS",
                "contenders": [
                    {
                        "name": "CITY HEALTH OFFICE OF TAGUM",
                        "subtitle": "City of Tagum",
                        "image": "../assets/photos/provider_top2_tagum.jpg"
                    },
                    {
                        "name": "MUNICIPAL HEALTH OFFICE OF KAPALONG",
                        "subtitle": "Municipality of Kapalong",
                        "image": "../assets/photos/provider_top1_kapalong.png"
                    },
                    {
                        "name": "MUNICIPAL HEALTH OFFICE OF STO. TOMAS",
                        "subtitle": "Municipality of Sto. Tomas",
                        "image": "../assets/photos/provider_top3_sto_tomas.jpg"
                    }
                ]
            },
            {
                "id": 2,
                "type": "podium_showcase",
                "title": "REVEALING TOP 3...",
                "category": "WHO IS OUR 3RD PLACE WINNER?",
                "categoryTag": "SHUFFLING TOP 3",
                "shuffle": True,
                "countdown": 5,
                "autoAdvance": True,
                "contenders": [
                    {
                        "name": "CITY HEALTH OFFICE OF TAGUM",
                        "subtitle": "City of Tagum",
                        "image": "../assets/photos/provider_top2_tagum.jpg"
                    },
                    {
                        "name": "MUNICIPAL HEALTH OFFICE OF KAPALONG",
                        "subtitle": "Municipality of Kapalong",
                        "image": "../assets/photos/provider_top1_kapalong.png"
                    },
                    {
                        "name": "MUNICIPAL HEALTH OFFICE OF STO. TOMAS",
                        "subtitle": "Municipality of Sto. Tomas",
                        "image": "../assets/photos/provider_top3_sto_tomas.jpg"
                    }
                ]
            },
            {
                "id": 3,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF STO. TOMAS",
                "number": 3,
                "highlightAward": True,
                "category": "3RD PLACE",
                "subtitle": "Overall Score: 63.00%",
                "image": "../assets/photos/provider_top3_sto_tomas.jpg",
                "autoConfetti": True,
                "categoryTag": "🥉 3RD PLACE · BRONZE"
            },
            {
                "id": 4,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF STO. TOMAS",
                "number": 4,
                "highlightAward": True,
                "noLogo": True,
                "category": "3RD PLACE\nTOP PERFORMING TB PROVIDING HEALTH CENTER FACILITY",
                "categoryTag": "🥉 3RD PLACE · PHOTO OP"
            },
            {
                "id": 5,
                "type": "podium_showcase",
                "title": "TWO FINALISTS REMAINING",
                "category": "REVEALING TOP 2...",
                "categoryTag": "SHUFFLING TOP 2",
                "shuffle": True,
                "countdown": 5,
                "autoAdvance": True,
                "contenders": [
                    {
                        "name": "CITY HEALTH OFFICE OF TAGUM",
                        "subtitle": "City of Tagum",
                        "image": "../assets/photos/provider_top2_tagum.jpg"
                    },
                    {
                        "name": "MUNICIPAL HEALTH OFFICE OF KAPALONG",
                        "subtitle": "Municipality of Kapalong",
                        "image": "../assets/photos/provider_top1_kapalong.png"
                    },
                    {
                        "name": "MUNICIPAL HEALTH OFFICE OF STO. TOMAS",
                        "subtitle": "Municipality of Sto. Tomas",
                        "image": "../assets/photos/provider_top3_sto_tomas.jpg",
                        "faded": True,
                        "justEliminated": True,
                        "rankLabel": "🥉 3RD PLACE"
                    }
                ]
            },
            {
                "id": 6,
                "type": "awardee",
                "title": "CITY HEALTH OFFICE OF TAGUM",
                "number": 6,
                "highlightAward": True,
                "category": "2ND PLACE",
                "subtitle": "Overall Score: 66.28%",
                "image": "../assets/photos/provider_top2_tagum.jpg",
                "autoConfetti": True,
                "categoryTag": "🥈 2ND PLACE · SILVER"
            },
            {
                "id": 7,
                "type": "awardee",
                "title": "CITY HEALTH OFFICE OF TAGUM",
                "number": 7,
                "highlightAward": True,
                "noLogo": True,
                "category": "2ND PLACE\nTOP PERFORMING TB PROVIDING HEALTH CENTER FACILITY",
                "categoryTag": "🥈 2ND PLACE · PHOTO OP"
            },
            {
                "id": 8,
                "type": "podium_showcase",
                "title": "AND OUR GRAND CHAMPION IS...",
                "category": "FINAL REVEAL",
                "categoryTag": "CHAMPION REVEAL",
                "countdown": 5,
                "autoAdvance": True,
                "contenders": [
                    {
                        "name": "CITY HEALTH OFFICE OF TAGUM",
                        "subtitle": "City of Tagum",
                        "image": "../assets/photos/provider_top2_tagum.jpg",
                        "faded": True,
                        "justEliminated": True,
                        "rankLabel": "🥈 2ND PLACE"
                    },
                    {
                        "name": "MUNICIPAL HEALTH OFFICE OF KAPALONG",
                        "subtitle": "Municipality of Kapalong",
                        "image": "../assets/photos/provider_top1_kapalong.png"
                    },
                    {
                        "name": "MUNICIPAL HEALTH OFFICE OF STO. TOMAS",
                        "subtitle": "Municipality of Sto. Tomas",
                        "image": "../assets/photos/provider_top3_sto_tomas.jpg",
                        "faded": True,
                        "rankLabel": "🥉 3RD PLACE"
                    }
                ]
            },
            {
                "id": 9,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF KAPALONG",
                "number": 9,
                "highlightAward": True,
                "category": "1ST PLACE",
                "subtitle": "Overall Score: 80.19%",
                "image": "../assets/photos/provider_top1_kapalong.png",
                "autoConfetti": "grand",
                "categoryTag": "🥇 1ST PLACE · GRAND CHAMPION"
            },
            {
                "id": 10,
                "type": "awardee",
                "title": "MUNICIPAL HEALTH OFFICE OF KAPALONG",
                "number": 10,
                "highlightAward": True,
                "noLogo": True,
                "category": "1ST PLACE\nTOP PERFORMING TB PROVIDING HEALTH CENTER FACILITY",
                "subtitle": "Overall Score: 80.19%",
                "categoryTag": "🥇 1ST PLACE · PHOTO OP"
            },
            {
                "id": 11,
                "type": "closing",
                "title": "CONGRATULATIONS TO OUR PODIUM CHAMPIONS!",
                "subtitle": "DAVNOR TB SUMMIT 2026",
                "citation": "In salute to Sto. Tomas, Tagum City, and Kapalong for their extraordinary leadership, dedication, and clinical excellence in eliminating Tuberculosis."
            }
        ]
    }
]

def make_index_html(cfg):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <script>if(location.protocol!=="file:"&&!location.pathname.endsWith("/")&&!location.pathname.endsWith(".html")){{location.replace(location.pathname+"/"+location.search+location.hash);}}</script>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>DAVNOR TB Summit 2026 — {cfg['title']}</title>
  <link rel="stylesheet" href="../../shared/css/floral-theme.css">
  <link rel="stylesheet" href="../../shared/css/tb-gala-theme.css?v=20261130">
</head>
<body>

  <div class="presentation-wrapper">
    <!-- Ambient Canvas Petals / Glitter Layer -->
    <canvas id="petalsCanvas" class="petals-canvas"></canvas>

    <!-- Slide Content Viewport -->
    <main id="slideViewport" class="slide-viewport" role="region" aria-label="Slide presentation viewport"></main>

    <!-- Bottom Floating Control Bar -->
    <nav id="controlBar" class="control-bar" aria-label="Presentation controls">
      <button class="control-btn" onclick="window.PresentationEngine.prev()" title="Previous Slide (← / ↑)" aria-label="Previous Slide">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="15 18 9 12 15 6"></polyline></svg>
      </button>

      <div id="slideCounter" class="slide-counter" aria-live="polite">01 / {len(cfg['slides']):02d}</div>

      <button class="control-btn" onclick="window.PresentationEngine.next()" title="Next Slide (→ / Space / Enter)" aria-label="Next Slide">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="9 18 15 12 9 6"></polyline></svg>
      </button>

      <span style="width: 1px; height: 20px; background: rgba(212, 175, 55, 0.4); margin: 0 4px;"></span>

      <button class="control-btn" onclick="window.PresentationEngine.toggleDrawer()" title="Order of Ceremony Grid (G / Esc)" aria-label="All Programme Segments">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
          <rect x="3" y="3" width="7" height="7"></rect>
          <rect x="14" y="3" width="7" height="7"></rect>
          <rect x="14" y="14" width="7" height="7"></rect>
          <rect x="3" y="14" width="7" height="7"></rect>
        </svg>
      </button>

      <button id="soundToggleBtn" class="control-btn" onclick="window.PresentationEngine.toggleSound()" title="Toggle Chime (M)" aria-label="Toggle Sound">
        <!-- populated dynamically by JS -->
      </button>

      <button class="control-btn" onclick="window.PresentationEngine.triggerConfetti()" title="Celebratory Confetti Burst (C)" aria-label="Celebrate">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
          <path d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83M2 12h4M18 12h4M4.93 19.07l2.83-2.83M16.24 7.76l2.83-2.83"></path>
        </svg>
      </button>

      <button class="control-btn" onclick="window.PresentationEngine.toggleFullscreen()" title="Fullscreen (F)" aria-label="Toggle Fullscreen">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
          <polyline points="15 3 21 3 21 9"></polyline>
          <polyline points="9 21 3 21 3 15"></polyline>
          <line x1="21" y1="3" x2="14" y2="10"></line>
          <line x1="3" y1="21" x2="10" y2="14"></line>
        </svg>
      </button>

      <a href="presenter.html" target="_blank" onclick="window.PresentationEngine.openPresenterView(event)" class="control-btn" title="Open Presenter View (P)" aria-label="Presenter View" style="text-decoration: none;">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
          <rect x="2" y="3" width="20" height="14" rx="2"></rect>
          <line x1="8" y1="21" x2="16" y2="21"></line>
          <line x1="12" y1="17" x2="12" y2="21"></line>
          <circle cx="7" cy="8" r="1"></circle>
          <line x1="11" y1="8" x2="17" y2="8"></line>
        </svg>
      </a>

      <button class="control-btn" onclick="window.PresentationEngine.togglePanelBorder()" title="Toggle Card Border (B)" aria-label="Toggle Border">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
          <rect x="3" y="3" width="18" height="18" rx="3" stroke-dasharray="4 3"></rect>
        </svg>
      </button>

      <a href="../index.html" class="control-btn" title="Return to TB Summit Hub" style="text-decoration: none;" aria-label="Ceremony Hub">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
          <path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path>
          <polyline points="9 22 9 12 15 12 15 22"></polyline>
        </svg>
      </a>
    </nav>

    <!-- Bottom Progress Indicator -->
    <div class="progress-bar-container">
      <div id="progressBar" class="progress-bar"></div>
    </div>
  </div>

  <!-- Slide Overview Grid Drawer Modal -->
  <aside id="drawerModal" class="drawer-modal" role="dialog" aria-modal="true" aria-label="Slide Directory">
    <div class="drawer-content">
      <div class="drawer-header">
        <div class="drawer-title">✦ DAVNOR TB Summit 2026 — {cfg['title']}</div>
        <input type="text" id="drawerSearch" class="drawer-search-input" placeholder="Search awardee, facility, category..." aria-label="Search programme">
        <button class="drawer-close-btn" onclick="window.PresentationEngine.toggleDrawer(false)" aria-label="Close drawer">&times;</button>
      </div>
      <div id="drawerGrid" class="drawer-grid"></div>
    </div>
  </aside>

  <!-- Presentation Scripts -->
  <script>
    window.DECK_KEY = '{cfg['key']}';
    window.OFFICIAL_LOGOS = ['../../shared/assets/logos/DDN.png', '../../shared/assets/logos/PHO-Logo.png'];
    window.THEME_PETAL_STOPS = [
      [[0, '140, 106, 28', 0.8], [0.5, '212, 175, 55', 0.75], [1, '247, 231, 161', 0.7]],
      [[0, '125, 130, 140', 0.75], [0.5, '192, 196, 204', 0.7], [1, '242, 243, 245', 0.7]],
      [[0, '184, 145, 42', 0.75], [0.5, '230, 199, 102', 0.65], [1, '255, 255, 255', 0.6]]
    ];
    window.PARTICLE_STYLE = 'glitter';
    window.THEME_CONFETTI = ['#D4AF37', '#F7E7A1', '#B8912A', '#C0C4CC', '#F2F3F5', '#7D828C'];
    window.DEFAULT_NO_PANEL = {'true' if TB_DEFAULT_NO_PANEL else 'false'};
  </script>
  <script src="slides-data.js"></script>
  <script src="../../shared/js/cloud-sync.js"></script>
  <script src="../../shared/js/presentation.js?v=20261130"></script>
</body>
</html>
"""

def make_presenter_html(cfg):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Presenter View — TB Summit 2026 {cfg['title']}</title>
  <link rel="stylesheet" href="../../shared/css/presenter-console.css">
  <link rel="stylesheet" href="../../shared/css/tb-gala-theme.css">
</head>
<body>
  <div class="presenter-shell">
    <header class="presenter-topbar">
      <div class="topbar-left">
        <button class="topbar-btn topbar-btn-primary" onclick="window.PresenterConsoleApp.openProjectorWindow()" title="Launch or Focus Projector Screen on External Monitor">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="3" width="20" height="14" rx="2"></rect><line x1="8" y1="21" x2="16" y2="21"></line><line x1="12" y1="17" x2="12" y2="21"></line></svg>
          Projector Screen ↗
        </button>
        <a href="index.html" class="topbar-btn" title="Exit to Standard Slide View">
          End Slide Show
        </a>
      </div>

      <div class="topbar-clocks">
        <div class="clock-item">
          <span class="clock-label">Elapsed</span>
          <span id="elapsedTimer" class="clock-value">00:00</span>
          <div class="timer-controls">
            <button id="timerToggleBtn" class="timer-btn" onclick="window.PresenterConsoleApp.toggleTimer()" title="Play / Pause Timer">⏸</button>
            <button class="timer-btn" onclick="window.PresenterConsoleApp.resetTimer()" title="Reset Timer">↺</button>
          </div>
        </div>
        <div class="clock-item">
          <span class="clock-label">Time</span>
          <span id="wallClock" class="clock-value">--:--:--</span>
        </div>
      </div>

      <div class="topbar-right">
        <a href="../index.html" class="topbar-btn" title="Return to TB Summit Hub">
          ✦ TB Summit Hub
        </a>
      </div>
    </header>

    <main class="presenter-main">
      <section class="presenter-live-pane">
        <div class="pane-header">
          <span class="pane-title">Current Slide</span>
          <span class="live-badge">Live on Projector</span>
        </div>
        <div class="presenter-live-preview">
          <iframe id="currentSlideFrame" class="slide-frame" src="index.html?mode=preview#0" title="Current Live Slide"></iframe>
        </div>
      </section>

      <section class="presenter-right-pane">
        <div class="presenter-search-box">
          <div class="search-input-wrapper">
            <svg class="search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
              <circle cx="11" cy="11" r="8"></circle>
              <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
            </svg>
            <input type="text" id="presenterSearch" class="presenter-search-input" placeholder="Search awardee, facility, category... (Press /)" autocomplete="off" spellcheck="false" />
            <button id="searchClearBtn" class="search-clear-btn" title="Clear Search">✕</button>
          </div>

          <div id="searchResultsList" class="search-results-list" role="listbox"></div>
        </div>

        <div class="presenter-next-wrapper">
          <div class="pane-header">
            <span class="pane-title">Next Slide</span>
            <span id="nextSlideLabel" class="live-badge" style="background: rgba(250, 198, 17, 0.2); color: #FAC611; border: 1px solid rgba(250, 198, 17, 0.5);">Slide 2</span>
          </div>
          <div class="presenter-next-preview">
            <iframe id="nextSlideFrame" class="slide-frame" src="index.html?mode=preview#1" title="Next Slide Preview"></iframe>
          </div>
        </div>

        <div class="presenter-notes-panel">
          <div class="notes-title">Current Details & Citations</div>
          <div id="slideNotesContent">Loading slide details...</div>
        </div>
      </section>
    </main>

    <footer class="presenter-bottombar">
      <div class="nav-controls">
        <button id="prevSlideBtn" class="nav-btn" onclick="window.PresenterConsoleApp.prev()" title="Previous Slide (← / ↑)">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="15 18 9 12 15 6"></polyline></svg>
        </button>
        <span id="slideCounter" class="slide-counter">Slide 1 of --</span>
        <button id="nextSlideBtn" class="nav-btn" onclick="window.PresenterConsoleApp.next()" title="Next Slide (→ / Space / Enter)">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="9 18 15 12 9 6"></polyline></svg>
        </button>
      </div>

      <div class="action-controls">
        <button class="action-btn" onclick="window.PresenterConsoleApp.triggerConfetti()" title="Trigger Celebration Confetti (C)">
          🎉 Confetti
        </button>
        <button class="action-btn" onclick="window.PresenterConsoleApp.triggerSound()" title="Play Award Chime (M)">
          🔔 Chime
        </button>
      </div>

      <div class="hotkeys-hint">
        <span><span class="hotkey-tag">← / →</span> Navigate</span>
        <span><span class="hotkey-tag">/</span> Search</span>
        <span><span class="hotkey-tag">C</span> Confetti</span>
        <span><span class="hotkey-tag">M</span> Chime</span>
      </div>
    </footer>
  </div>

  <script>
    window.DECK_KEY = '{cfg["key"]}';
  </script>
  <script src="slides-data.js"></script>
  <script src="../../shared/js/cloud-sync.js"></script>
  <script src="../../shared/js/presenter-console.js"></script>
</body>
</html>
"""

def make_slides_data_js(cfg):
    js_content = f"""(function () {{
  // Source: DAVNOR END TB SUMMIT 2026 (Technical Cue Guide & Awards Catalog)
  var data = {json.dumps(cfg['slides'], indent=2, ensure_ascii=False)};

  window.SLIDES_DATA = data;
  window.DECKS_CATALOG = window.DECKS_CATALOG || {{}};
  window.DECKS_CATALOG['{cfg['key']}'] = data;
}})();
"""
    return js_content

if __name__ == '__main__':
    for cfg in DECKS_CONFIG:
        deck_dir = os.path.join(BASE_DIR, cfg['folder'])
        os.makedirs(deck_dir, exist_ok=True)

        # Write slides-data.js
        slides_path = os.path.join(deck_dir, 'slides-data.js')
        with open(slides_path, 'w', encoding='utf-8') as f:
            f.write(make_slides_data_js(cfg))

        # Write index.html
        index_path = os.path.join(deck_dir, 'index.html')
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(make_index_html(cfg))

        # Write presenter.html
        presenter_path = os.path.join(deck_dir, 'presenter.html')
        with open(presenter_path, 'w', encoding='utf-8') as f:
            f.write(make_presenter_html(cfg))

        print(f"Generated {cfg['folder']}: {len(cfg['slides'])} slides.")

    print(f"All {len(DECKS_CONFIG)} TB Summit decks generated successfully!")
