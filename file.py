def get_str():
    with open('tab.csv', 'r', encoding='utf-8') as arquivo:
        csv_string = arquivo.read()

    dir_str = ",(NORTH OR SOUTH OR EAST OR WEST OR NORTH_EAST OR SOUTH_EAST OR NORTH_WEST OR SOUTH_WEST)"
    status_str = ",(ACTIVATE OR DEACTIVATE OR CALIBRATE)"
    land_str = ",(AUTO_LANDING OR WAIT OR GO_HOME OR DEACTIVATE)"
    load_str = ",(LOAD OR UNLOAD OR CANCEL)"
    start_str = ",(START OR PAUSE OR STOP OR RESUME OR CANCEL OR RECOVER)"
    pitch_str = ",(PITCH OR ROLL OR YAM)"
    automatic_str = ",(AUTOMATIC OR MANUAL)"
    land2_str = ",(LAND OR OBSTACLE OR DESTINATION OR ORIGIN OR WATER)"
    csv_string=csv_string.replace(",NORTH", dir_str)
    csv_string=csv_string.replace(",ACTIVATE", status_str)
    csv_string=csv_string.replace(",START", start_str)
    csv_string=csv_string.replace(",RESUME", start_str)
    csv_string=csv_string.replace(",PITCH", pitch_str)
    csv_string=csv_string.replace(",PAUSE", start_str)
    csv_string=csv_string.replace(",LOAD", load_str)
    csv_string=csv_string.replace(",AUTO LANDING", land_str)
    csv_string=csv_string.replace(",DEACTIVATE", status_str)
    csv_string=csv_string.replace(",CALIBRATE", status_str)
    csv_string=csv_string.replace(",CANCEL", start_str)
    csv_string=csv_string.replace(",LAND", land2_str)
    csv_string=csv_string.replace(",AUTOMATIC", automatic_str)

    print(csv_string)

    return csv_string

