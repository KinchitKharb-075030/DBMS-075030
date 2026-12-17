// Run once in mongosh, after importing the raw CSV files
use MediCareDB

// Backup
db.Appointments.aggregate([{$out: "Appointments_raw"}])
db.Patients.aggregate([{$out: "Patients_raw"}])
db.Doctor.aggregate([{$out: "Doctor_raw"}])

db.Doctor.updateMany({specialization: "cardiologist"}, {$set: {specialization: "Cardiologist"}})
db.Doctor.updateMany({specialization: "Dermatolgist"}, {$set: {specialization: "Dermatologist"}})
db.Patients.updateMany({gender: {$in: ["M", "male"]}}, {$set: {gender: "Male"}})
db.Patients.updateMany({gender: "female"}, {$set: {gender: "Female"}})
db.Patients.updateMany({}, [{$set: {age: {$toInt: "$age"}}}])
db.Patients.updateMany({$or: [{age: {$gt: 120}}, {age: {$lt: 0}}]}, {$set: {age: null}})
db.Appointments.updateMany({status: "completed"}, {$set: {status: "Completed"}})
db.Appointments.updateMany({status: "cancelled"}, {$set: {status: "Cancelled"}})
db.Appointments.updateMany({patientId: /^P\d{2}$/}, [{$set: {patientId: {$concat: ["P0", {$substrCP: ["$patientId", 1, 2]}]}}}])
db.Appointments.updateMany({}, [{$set: {fee: {$toInt: {$replaceAll: {input: {$toString: "$fee"}, find: "Rs ", replacement: ""}}}}}])
db.Appointments.updateMany({appointmentDateTime: {$type: "string"}}, [{$set: {appointmentDateTime: {$dateFromString: {dateString: "$appointmentDateTime", format: {$cond: [{$regexMatch: {input: "$appointmentDateTime", regex: "/"}}, "%d/%m/%Y %H:%M", "%Y-%m-%d %H:%M"]}}}}}])
db.Doctor.updateMany({}, [{$set: {experience: {$toInt: "$experience"}, consultationFee: {$toInt: "$consultationFee"}}}])
