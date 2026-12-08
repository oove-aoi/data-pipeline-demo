package com.example.javaAPI.Repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;

import com.example.javaAPI.Entity.ExchangeRate;

public interface ExchangeRateRepository extends JpaRepository<ExchangeRate, Long> {
    public List<ExchangeRate> findAllByCurrency(String currency);
} 