## parse benchmark: small-test-case

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-small-test-case-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-small-test-case-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: small-test-case

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-small-test-case-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-small-test-case-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-small-test-case: MB/s](./ryml-bm-parse-small-test-case-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-small-test-case-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-small-test-case: CPU time](./ryml-bm-parse-small-test-case-cmp-cpu_time_ms.png)](./ryml-bm-parse-small-test-case-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                parse benchmark: small-test-case                                |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  286.65 |  19.04x | 1804.36% |          1.01 |       0.05x |     -94.75% |
| ryml.ievt_noresize  |  278.77 |  18.52x | 1752.00% |          1.04 |       0.05x |     -94.60% |
| ryml.tree           |  284.80 |  18.92x | 1792.03% |          1.02 |       0.05x |     -94.71% |
| libyaml_arena       |   77.55 |   5.15x |  415.22% |          3.73 |       0.19x |     -80.59% |
| libyaml_arena_reuse |   78.21 |   5.20x |  419.61% |          3.70 |       0.19x |     -80.75% |
| libfyaml_arena      |   48.37 |   3.21x |  221.35% |          5.98 |       0.31x |     -68.88% |
| yamlcpp_arena       |   15.05 |   1.00x |    0.00% |         19.21 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

