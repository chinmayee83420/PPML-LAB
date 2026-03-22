def employee(**details):
    for k,v in details.items():
        print(k,":",v)
employee(name="chinu", id=101, dept="IT")