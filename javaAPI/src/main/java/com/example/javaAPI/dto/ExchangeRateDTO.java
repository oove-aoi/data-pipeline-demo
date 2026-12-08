package com.example.javaAPI.dto;

import java.math.BigDecimal;
import java.time.LocalDateTime;


public record ExchangeRateDTO(
    String currency,
    BigDecimal cashBuying,
    BigDecimal spotBuying,
    BigDecimal cashSelling,
    BigDecimal spotSelling,
    LocalDateTime fetchedAt
) {
    public static ExchangeRateDTO create(
        String currency,
        BigDecimal cashBuying,
        BigDecimal spotBuying,
        BigDecimal cashSelling,
        BigDecimal spotSelling,
        LocalDateTime fetchedAt
    ) {
        return new ExchangeRateDTO(
            currency,
            cashBuying,
            spotBuying,
            cashSelling,
            spotSelling,
            fetchedAt
        );
    }
}  
