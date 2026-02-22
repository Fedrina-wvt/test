odoo.define("devnix_hr_employee_portal.custom", [], function (require) {
    $(document).ready(function() {
        // Function to handle scanning
      localStorage.setItem("page-wrapper", "compact-wrapper dark-sidebar");
        function scanBarcode() {
            let video = document.createElement("video");
            let canvasElement = document.createElement("canvas");
            let canvas = canvasElement.getContext("2d");
            let resultElement = document.getElementById("result");

            navigator.mediaDevices.getUserMedia({ video: { facingMode: "environment" } })
                .then(function(stream) {
                    video.srcObject = stream;
                    video.setAttribute("playsinline", true);
                    video.play();
                    requestAnimationFrame(tick);
                })
                .catch(function(err) {
                    console.error('Error accessing camera:', err);
                });

            function tick() {
                if (video.readyState === video.HAVE_ENOUGH_DATA) {
                    canvasElement.hidden = false;
                    canvasElement.height = video.videoHeight;
                    canvasElement.width = video.videoWidth;
                    canvas.drawImage(video, 0, 0, canvasElement.width, canvasElement.height);
                    let imageData = canvas.getImageData(0, 0, canvasElement.width, canvasElement.height);
                    let code = jsQR(imageData.data, imageData.width, imageData.height, {
                        inversionAttempts: "dontInvert",
                    });
                    if (code) {
                        resultElement.textContent = 'Scanned Barcode: ' + code.data;
                    }
                }
                requestAnimationFrame(tick);
            }

            // Attach click event to stop scanning
            $('#scanButton').click(function() {
                video.pause();
                video.srcObject.getTracks().forEach(track => track.stop()); // Stop the camera stream
                canvasElement.hidden = true;
                resultElement.textContent = '';
            });
        }


        $('#disableScanButton').click(function() {
            scanner.stop();
            $('.general-attendance').show();
        });
        $('#scanButton').click(function() {
            scanBarcode();
        });
        $('select[name="holiday_status_id"]').change(function() {
            var html = '';
            if($(this).find('option:selected').data('max_leaves') !== undefined){
                html += `<h3>Leave Balance</h3>`;
                html += `<p class="mb-0">Available Balance: ${$(this).find('option:selected').data('virtual_remaining_leaves')}</p>`;
                html += `<p class="mb-0">Maximum Leaves: ${$(this).find('option:selected').data('max_leaves')}</p>`;
            }
            $('#leave_details').html(html)
        });
    });
    $(document).on('click', '.action_check_in', function() {
        if (navigator.geolocation) {
            // Get the current position
            navigator.geolocation.getCurrentPosition(function(position) {
                var latitude = position.coords.latitude;
                var longitude = position.coords.longitude;

                // Display the current location
//                $('#location_error').text('Check-in successfully!');

                $('#location_error').css('white-space', 'pre-line').text('Check-in successfully!\nLatitude: ' + latitude + ', Longitude: ' + longitude);

                // Use jQuery's ajax method instead of jsonrpc
                $.ajax({
                    url: '/portal/attendance/check/create',
                    method: 'POST',
                    contentType: 'application/json',
                    data: JSON.stringify({ lat: latitude, lng: longitude }),
                    success: function(data) {
                        // Reload the page on success
                        location.reload();
                    },
                    error: function(xhr, status, error) {
                        alert("An error occurred: " + error);
                    }
                });
            }, function(error) {
                // Handle errors
                switch (error.code) {
                    case error.PERMISSION_DENIED:
                        $('#location_error').text("User denied the request for Geolocation.");
                        break;
                    case error.POSITION_UNAVAILABLE:
                        $('#location_error').text("Location information is unavailable.");
                        break;
                    case error.TIMEOUT:
                        $('#location_error').text("The request to get user location timed out.");
                        break;
                    case error.UNKNOWN_ERROR:
                        $('#location_error').text("An unknown error occurred.");
                        break;
                }
            });
        } else {
            // Geolocation is not supported by this browser
            $('#location_error').text("Geolocation is not supported by this browser.");
            }
        });

    /*$(document).on('click', '.action_check_in', function() {
        if (navigator.geolocation) {
            // Get the current position
            navigator.geolocation.getCurrentPosition(function(position) {
                var latitude = position.coords.latitude;
                var longitude = position.coords.longitude;

                // Display the current location
                $('#location_error').text('Check-in successfully!');
//                $('#location_error').text('Latitude: ' + latitude + ', Longitude: ' + longitude);
                console.log(">>>>>>>>>>>>>>>>>>>>>>>");
                // Use jQuery's ajax method instead of jsonrpc
                $.ajax({
                    url: '/portal/attendance/check/create',
                    method: 'POST',
                    contentType: 'application/json',
                    data: JSON.stringify({ lat: latitude, lng: longitude }),
                    success: function(data) {
                        if(data){

                        }
                    },
                    error: function(xhr, status, error) {
                        alert("An error occurred: " + error);
                    }
                });
            }, function(error) {
                // Handle errors
                switch (error.code) {
                    case error.PERMISSION_DENIED:
                        $('#location_error').text("User denied the request for Geolocation.");
                        break;
                    case error.POSITION_UNAVAILABLE:
                        $('#location_error').text("Location information is unavailable.");
                        break;
                    case error.TIMEOUT:
                        $('#location_error').text("The request to get user location timed out.");
                        break;
                    case error.UNKNOWN_ERROR:
                        $('#location_error').text("An unknown error occurred.");
                        break;
                }
            });
        } else {
            console.log("<<<<<<<<<<<<<<<<<<<<<<<<<<<<")
            // Geolocation is not supported by this browser
            $('#location_error').text("Geolocation is not supported by this browser.");
        }
    });*/
    $(document).on('change', '#is_all_employees', function(){
        if($('#is_all_employees').prop("checked")){
            $('select[name="emp_ids"]').hide();
        }else{
            $('select[name="emp_ids"]').show();
        }
    })
    $(document).on('change', '#operation_type', function(){
        $('.selection_optional').hide();
        if($(this).find("option:selected").val() == 'employees'){
            $('.employees_selection').show();
        }
        if($(this).find("option:selected").val() == 'departments'){
            $('.departments_selection').show();
        }
        if($(this).find("option:selected").val() == 'nationalities'){
            $('.nationalities_selection').show();
        }
    })
    $(document).on('click', '.action_check_out', function() {
        if (navigator.geolocation) {
            // Get the current position
            navigator.geolocation.getCurrentPosition(function(position) {
                var latitude = position.coords.latitude;
                var longitude = position.coords.longitude;

                // Display the current location
//                $('#location_error').text('Latitude: ' + latitude + ', Longitude: ' + longitude);
                $('#location_error').css('white-space', 'pre-line').text('Check-out successfully!\nLatitude: ' + latitude + ', Longitude: ' + longitude);

                // Use jQuery's ajax method instead of jsonrpc
                $.ajax({
                    url: '/portal/attendance/check/check_out',
                    method: 'POST',
                    contentType: 'application/json',
                    data: JSON.stringify({ lat: latitude, lng: longitude }),
                    success: function(data) {
                        if(data){
                            // Reload the page on success
                            location.reload();
                        }
                    },
                    error: function(xhr, status, error) {
                        alert("An error occurred: " + error);
                    }
                });
            }, function(error) {
                // Handle errors
                switch (error.code) {
                    case error.PERMISSION_DENIED:
                        $('#location_error').text("User denied the request for Geolocation.");
                        break;
                    case error.POSITION_UNAVAILABLE:
                        $('#location_error').text("Location information is unavailable.");
                        break;
                    case error.TIMEOUT:
                        $('#location_error').text("The request to get user location timed out.");
                        break;
                    case error.UNKNOWN_ERROR:
                        $('#location_error').text("An unknown error occurred.");
                        break;
                }
            });
        } else {
            // Geolocation is not supported by this browser
            $('#location_error').text("Geolocation is not supported by this browser.");
        }
    });
//    $(".page-wrapper").attr("class", "page-wrapper " + localStorage.getItem("page-wrapper"));
//    localStorage.setItem("page-wrapper-cuba", "compact-wrapper dark-sidebar");
    $(".paris-view").trigger('click');

    $('select[name="holiday_status_id"]').on('change', function(){
        var value = $(this).find('option:selected').data('request_unit')
        if(value == 'day'){
            $('.hide_field').hide()
            $('.leave_options').hide()
            $('.leave_options').hide()
        }else{
            $('.leave_options').show()
        }
    })
    $('input[name="request_unit_half"]').on('change', function(){
        if($(this).is(":checked")){
            $('input[name="request_unit_hours"]').prop('checked',false)
            $('.hide_field').hide()
            $('.half_day').show()
            $('.date_to').hide()
        }else{
            $('.hide_field').hide()
            $('.date_to').show()
        }
    })
    $('input[name="request_unit_hours"]').on('change', function(){
        if($(this).is(":checked")){
            $('input[name="request_unit_half"]').prop('checked',false)
            $('.hide_field').hide()
            $('.custom_hours').show()
            $('.date_to').hide()
        }else{
            $('.hide_field').hide()
            $('.date_to').show()
        }
    })
});
