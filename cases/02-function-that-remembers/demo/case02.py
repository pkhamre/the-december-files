def create_report(service, findings=[]):
    findings.append(service)
    return findings


print(create_report("api"))
print(create_report("worker"))
print(create_report("auth"))
