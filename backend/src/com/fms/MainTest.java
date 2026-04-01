package com.fms;

import com.fms.ml.MLService;

public class MainTest {

    public static void main(String[] args) {

        try {

            String json = """
            {
                "N": 90,
                "P": 40,
                "K": 40,
                "temperature": 25,
                "humidity": 80,
                "ph": 6.5,
                "rainfall": 200
            }
            """;

            String result = MLService.predictCrop(json);
            System.out.println("ML Response: " + result);

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
