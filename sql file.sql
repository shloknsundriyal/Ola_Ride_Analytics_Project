create database OLA_DATA
GO

use OLA_DATA
GO 

select * from ola 


--1. Retrieve all successful bookings
select count(*) as total_count  
from ola 
where booking_status = 'success';


--2. Find the average ride distance for each vehicle type
select vehicle_type , round(avg(cast(ride_distance as FLOAT)),2) as avgdistance_KM
from ola 
group by vehicle_type 
order by avg(ride_distance) desc 


--3. Get the total number of cancelled rides by customers
select count (*) AS Customer_Cancelled_Rides
FROM ola
WHERE Booking_Status = 'Canceled by Customer';


--4. List the top 5 customers who booked the highest number of rides:
select top 5
	customer_id ,
	count(*) as booking_count 
from ola 
group by customer_id
order by booking_count desc 


--5. Get the number of rides cancelled by drivers due to personal and car-related issues:
select count(canceled_rides_by_driver) as cancel_count 
from ola 
where incomplete_rides_reason = 'personal and car-related issues'


--6. Find the maximum and minimum driver ratings for Prime Sedan bookings:
select 
	max(driver_ratings) as max_rating,
	min(driver_ratings) as min_rating
from ola 
where vehicle_type = 'Prime Sedan'
and booking_status = 'success'


--7. Retrieve all rides where payment was made using UPI:
select customer_id , booking_id, vehicle_type
from ola 
where payment_method = 'UPI'
and booking_status = 'success'


--8. Find the average customer rating per vehicle type
select vehicle_type , round(avg(customer_rating),2) as avg_cust_rating 
from ola 
group by vehicle_type 


--9. Calculate the total booking value of rides completed successfully
select 
    sum(Booking_Value) as total_successful_revenue,
    count(*) as total_successfull_ride
from ola
where Booking_Status = 'Success';
 

--10. List all incomplete rides along with the reason
select 
    Booking_ID,
    Customer_ID,
    Vehicle_Type,
    Pickup_Location,
    Drop_Location,
    Incomplete_Rides_Reason
from ola
where Incomplete_Rides = 1
  

                                                                       --advance business insights 

--Finding Peak demand hours
SELECT DATEPART(HOUR, time) AS hour, COUNT(*) AS total_rides
FROM ola
GROUP BY DATEPART(HOUR, time)
ORDER BY  DATEPART(HOUR, time);


--Finding out the cancellation rate % 
SELECT 
    COUNT(CASE WHEN booking_status NOT LIKE 'success' THEN 1 END) * 100.0 / COUNT(*) AS cancellation_rate
FROM ola;


-- Finding insights on Driver performance 
SELECT 
   vehicle_type,
   AVG(driver_ratings) AS avg_driver_rating,
   COUNT(*) AS total_rides
FROM ola
WHERE booking_status = 'success'
GROUP BY vehicle_type
ORDER BY avg_driver_rating DESC;


--time series analysis 
select 
    date_only,
    sum(booking_value) as daily_revenue
from ola
where booking_status = 'success'
group by date_only
order by date_only;


--Insights on high cancellation zones 
select 
    pickup_location,
    count(*) as cancellations
from ola
where booking_status NOT LIKE 'success'
group by  pickup_location
order by cancellations desc;


-- Finding revenue by diff payment method 
SELECT
    Payment_Method,
    sum(Booking_Value) as Total_Revenue,
    count(*) as Ride_Count,
    round(avg(cast(Booking_Value AS FLOAT)), 2) as Avg_Fare
from ola
where Booking_Status = 'Success'
and Payment_Method <> 'Not Applicable'
group by  Payment_Method
orddr by Total_Revenue DESC;

select * from ola 


SELECT @@SERVERNAME;