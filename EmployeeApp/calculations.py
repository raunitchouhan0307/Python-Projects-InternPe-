def calculate_allowances(bsal)->list:
    hra = bsal *0.20
    da = bsal *0.10
    return hra,da

def calculate_gross_salary(bsal,ha,da)->int:
    gsal = bsal +ha + da
    return gsal