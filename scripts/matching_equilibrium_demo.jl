#!/usr/bin/env julia
"""
Illustrative aggregate two-sided matching-equilibrium scenarios.

This is a transparent teaching toy, NOT an empirically estimated forecast or a
structural model of a real marriage market. It uses aggregate hypothetical
counts and must not rank or evaluate individuals.

Run:
  julia --project=. scripts/matching_equilibrium_demo.jl --side-a 100000 --side-b 95000 --search-efficiency 0.00002 --ai-lift 0.15 --output matching_equilibrium_scenarios.csv
"""

if Base.active_project() == nothing
    # No project environment is required for the Julia Base implementation.
end

const USAGE = "Usage: julia scripts/matching_equilibrium_demo.jl [--side-a N] [--side-b N] [--search-efficiency X] [--ai-lift X] [--surplus-per-match X] [--output FILE]"

function parse_float(args, key, default)
    pos = findfirst(isequal(key), args)
    pos === nothing && return default
    pos == length(args) && error("Missing value for $key")
    return parse(Float64, args[pos + 1])
end

function parse_string(args, key, default)
    pos = findfirst(isequal(key), args)
    pos === nothing && return default
    pos == length(args) && error("Missing value for $key")
    return args[pos + 1]
end

function matching_equilibrium(supply_a::Real, supply_b::Real,
                             efficiency::Real, ai_access::Real,
                             ai_lift::Real, surplus_per_match::Real)
    supply_a >= 0 && supply_b >= 0 || error("Aggregate supplies cannot be negative")
    efficiency >= 0 && ai_lift >= 0 && surplus_per_match >= 0 || error("Efficiency, AI lift, and surplus must be non-negative")
    0 <= ai_access <= 1 || error("AI access must be between 0 and 1")

    smaller = min(supply_a, supply_b)
    larger = max(supply_a, supply_b)
    effective_access = 1.0 + ai_lift * ai_access
    match_fraction = 1.0 - exp(-efficiency * effective_access * larger)
    matches = min(smaller, smaller * match_fraction)

    return (
        supply_side_a = Float64(supply_a),
        supply_side_b = Float64(supply_b),
        ai_access_index = Float64(ai_access),
        effective_search_access = effective_access,
        equilibrium_matches_toy_model = matches,
        unmatched_side_a = supply_a - matches,
        unmatched_side_b = supply_b - matches,
        match_rate_side_a = supply_a == 0 ? 0.0 : matches / supply_a,
        match_rate_side_b = supply_b == 0 ? 0.0 : matches / supply_b,
        assumed_surplus_per_match = Float64(surplus_per_match),
        aggregate_surplus_toy_units = matches * surplus_per_match,
        interpretation = "illustrative scenario only; not a forecast or causal AI effect",
    )
end

function csv_escape(value)
    text = string(value)
    if occursin(',', text) || occursin('"', text) || occursin('\n', text)
        return "\"" * replace(text, '"' => "\"\"") * "\""
    end
    return text
end

function main()
    args = ARGS
    if "--help" in args || "-h" in args
        println(USAGE)
        println("This script implements no real calibration or empirical general-equilibrium estimation.")
        return 0
    end

    side_a = parse_float(args, "--side-a", 100000.0)
    side_b = parse_float(args, "--side-b", 95000.0)
    efficiency = parse_float(args, "--search-efficiency", 0.00002)
    ai_lift = parse_float(args, "--ai-lift", 0.15)
    surplus = parse_float(args, "--surplus-per-match", 1.0)
    output = parse_string(args, "--output", "matching_equilibrium_scenarios.csv")

    baseline = matching_equilibrium(side_a, side_b, efficiency, 0.0, ai_lift, surplus)
    ai = matching_equilibrium(side_a, side_b, efficiency, 1.0, ai_lift, surplus)

    names = propertynames(baseline)
    mkpath(dirname(abspath(output)))
    open(output, "w") do io
        println(io, join(["scenario"; String.(names)], ','))
        for (scenario, row) in (("baseline_no_ai_assumption", baseline), ("hypothetical_ai_access_assumption", ai))
            values = [scenario; [getproperty(row, name) for name in names]]
            println(io, join(csv_escape.(values), ','))
        end
    end

    println("Wrote illustrative scenarios to $output")
    println("Do not interpret the AI scenario difference as an estimated causal effect or a real 2026 forecast.")
    return 0
end

main()
