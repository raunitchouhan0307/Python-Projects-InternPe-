import input_data
import calculations
import display
def main():
    id, name, bsal = input_data.get_employee_details()
    hra,da = calculations.calculate_allowances(bsal)
    gsal = calculations.calculate_gross_salary(bsal,hra,da)
    display.show_salary_details(id,name,bsal,hra,da,gsal)
main()
