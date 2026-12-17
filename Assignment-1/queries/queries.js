use MediCareDB

// 1. Insert, then remove the test document
db.Patients.insertOne({_id: "P041", name: "Test Patient", age: 30, gender: "Male", city: "Delhi"})
db.Patients.deleteOne({_id: "P041"})

// 2. Filter
db.Appointments.find({status: "Scheduled"})

// 3. Projection
db.Patients.find({city: "Delhi"}, {_id: 0, name: 1, age: 1})

// 4. Sorting
db.Doctor.find({}, {_id: 0, name: 1, specialization: 1, consultationFee: 1}).sort({consultationFee: -1}).limit(5)

// 5. Count
db.Appointments.countDocuments({status: "Completed"})

// 6. Date filter
db.Appointments.find({appointmentDateTime: {$gte: ISODate("2026-12-01"), $lt: ISODate("2027-01-01")}}).sort({appointmentDateTime: 1})

// 7. Appointment with patient and doctor names
db.Appointments.aggregate([
  {$lookup: {from: "Patients", localField: "patientId", foreignField: "_id", as: "patient"}},
  {$lookup: {from: "Doctor", localField: "doctorId", foreignField: "_id", as: "doctor"}},
  {$unwind: "$patient"},
  {$unwind: "$doctor"},
  {$project: {_id: 1, patient: "$patient.name", doctor: "$doctor.name", status: 1}},
  {$limit: 5}
])

// 8. Earnings per doctor
db.Appointments.aggregate([
  {$match: {status: "Completed"}},
  {$group: {_id: "$doctorId", visits: {$sum: 1}, total: {$sum: "$fee"}}},
  {$lookup: {from: "Doctor", localField: "_id", foreignField: "_id", as: "doctor"}},
  {$unwind: "$doctor"},
  {$project: {_id: 0, doctor: "$doctor.name", visits: 1, total: 1}},
  {$sort: {total: -1}}
])
