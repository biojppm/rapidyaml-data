## emit benchmark: small-test-case

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-small-test-case-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-small-test-case-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: small-test-case

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-small-test-case-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-small-test-case-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-small-test-case: MB/s](./ryml-bm-emit-small-test-case-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-small-test-case-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-small-test-case: CPU time](./ryml-bm-emit-small-test-case-cmp-cpu_time_ms.png)](./ryml-bm-emit-small-test-case-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                               emit benchmark: small-test-case                                |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  537.00 |  51.47x | 5047.25% |          0.54 |       0.02x |     -98.06% |
| ryml.tree         |  510.20 |  48.90x | 4790.36% |          0.57 |       0.02x |     -97.96% |
| fyaml_str_reserve |   64.33 |   6.17x |  516.57% |          4.49 |       0.16x |     -83.78% |
| fyaml_str         |   64.25 |   6.16x |  515.88% |          4.50 |       0.16x |     -83.76% |
| fyaml_ostream     |   59.14 |   5.67x |  466.86% |          4.89 |       0.18x |     -82.36% |
| yamlcpp_          |   10.43 |   1.00x |    0.00% |         27.71 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

