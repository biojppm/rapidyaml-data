## emit benchmark: cjk-nopunct

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-cjk-nopunct-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-cjk-nopunct-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: cjk-nopunct

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-cjk-nopunct-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-cjk-nopunct-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-cjk-nopunct: MB/s](./ryml-bm-emit-cjk-nopunct-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-cjk-nopunct-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-cjk-nopunct: CPU time](./ryml-bm-emit-cjk-nopunct-cmp-cpu_time_ms.png)](./ryml-bm-emit-cjk-nopunct-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                  emit benchmark: cjk-nopunct                                  |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1196.89 | 150.27x | 14927.10% |          0.27 |       0.01x |     -99.33% |
| ryml.tree         | 1515.52 | 190.27x | 18927.43% |          0.21 |       0.01x |     -99.47% |
| fyaml_str_reserve |   61.51 |   7.72x |   672.24% |          5.16 |       0.13x |     -87.05% |
| fyaml_str         |   61.84 |   7.76x |   676.46% |          5.13 |       0.13x |     -87.12% |
| fyaml_ostream     |   60.99 |   7.66x |   665.75% |          5.20 |       0.13x |     -86.94% |
| yamlcpp_          |    7.96 |   1.00x |     0.00% |         39.83 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

