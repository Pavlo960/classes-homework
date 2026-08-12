from task import Car


def run_tests():
    car = Car("Toyota", "Corolla")
    car.drive(100)
    result = car.drive(50)
    assert car.mileage == 150
    assert result == "Toyota Corolla now has 150 miles"


if __name__ == "__main__":
    run_tests()
    print("All tests passed! ✅")
