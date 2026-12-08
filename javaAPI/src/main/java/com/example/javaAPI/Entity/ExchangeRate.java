package com.example.javaAPI.Entity;

import java.math.BigDecimal;
import java.time.LocalDateTime;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.Table;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

@Entity 
@Table(name = "raw_exchange_rates")
@NoArgsConstructor 
@Getter 
@Setter 
public class ExchangeRate {
    @Id 
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;

    @Column(name = "currency", length = 10, nullable = false)
    private String currency;

    @Column(name = "cash_buying", precision = 10, scale = 4)
    private BigDecimal cashBuying;

    @Column(name = "spot_buying", precision = 10, scale = 4)
    private BigDecimal spotBuying;

    @Column(name = "cash_selling", precision = 10, scale = 4)
    private BigDecimal cashSelling;

    @Column(name = "spot_selling", precision = 10, scale = 4)
    private BigDecimal spotSelling;

    @Column(name = "fetched_at", nullable = false)
    private LocalDateTime fetchedAt;

    
}
